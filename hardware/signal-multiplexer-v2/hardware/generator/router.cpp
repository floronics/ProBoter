// Projekteigener Mehrlagen-Router fuer mux-v2: Verhandlungsverfahren (PathFinder) auf 0,1-mm-Raster, oktilinear, Enden exakt auf Pad- und Viamitten.
// Eingabe/Ausgabe: Textformat von route.py. Lagen: 0 = F.Cu, 1 = In2.Cu, 2 = B.Cu (In1 ist Masseflaeche).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <array>
#include <string>
#include <algorithm>
#include <queue>
#include <ctime>
#include <cstring>
#include <map>
#include <set>
#include <thread>
#include <atomic>
#include <chrono>
using namespace std;
typedef pair<double,double> Pt;
static const double G=0.1; static int NX,NY; static const int NL=3; static const double EPS=0.049; // Reserve fuer das Verschieben von Linien vom Raster auf die Pad-Mitte

struct Cls{double h,c;}; static vector<Cls> K;                 // Breitenklassen: halbe Breite, Abstand
struct Seg{Pt a,b;int l;double h;}; struct Via{Pt p;double r=0.3,d=0.15;};
struct Pad{int net;int mask;double cx,cy;vector<Pt> poly;double drill;int hole;double ax,ay;};
struct Net{string name;int k;int mask;double viac;int plane;int prio;vector<int> pads;vector<Seg> seg;vector<Via> via;bool fail=false;set<int> dead;vector<Seg> fs;vector<Via> fv;bool isl=false; // feste Teile aus frueheren Stufen, isl: darf Insel und Spalt queren
int fixed=0;vector<char> pl;};
static vector<Pad> P;static vector<Net> N;struct Poly{int net,mask;vector<Pt> p;int kind;};static vector<Poly> Z;
static double VR=0.3,VD=0.15,HH=0.25;                          // Via-Radius, Bohrradius, Loch-zu-Loch
static vector<vector<int16_t>> hard;                           // [klasse*NL+l][zelle]: 0 frei, n+1 Besitzer, -1 mehrere
static vector<vector<uint8_t>> use_;                           // Belegung durch verlegte Netze
static vector<int16_t> vhard[4];static const double VC[4]={.15,.2,.25,.3}; // Via-Sperren je Abstand der eigenen Klasse
struct Nd{uint32_t g=0,s=0;int8_t d=0,c=0;}; // c: Zelle abgeschlossen, wird nicht wieder geoeffnet
struct Bucket;struct Ctx{Bucket*bq=nullptr;vector<int16_t> vself;vector<Nd> nd;vector<char> tgt;uint32_t stamp=0;};static __thread Ctx*X=nullptr; // Arbeitsspeicher je Faden
static vector<uint8_t> vuse[4];static inline int vk(int n){double c=K[N[n].k].c;return c<.16?0:c<.21?1:c<.26?2:3;}
static vector<int16_t> plane,plane2; // Ebenen auf In1 und In2
static inline bool onpl(int c,int id){return plane[c]==id||plane2[c]==id;}static vector<uint16_t> hist[NL];static vector<uint8_t> viah;
static vector<char> spalt; // Spalt zwischen den Masseflaechen auf L2: queren ist erlaubt, laengs laufen teuer
static vector<int16_t> own2; // Versorgungsflaeche auf In2
static vector<uint8_t> gapm; // PGND-Insel samt Spalt: nur fuer Netze mit Pads auf der Insel
static inline int id(int x,int y){return y*NX+x;}
static double segd(double px,double py,Pt a,Pt b){double dx=b.first-a.first,dy=b.second-a.second,l=dx*dx+dy*dy,t=l>0?((px-a.first)*dx+(py-a.second)*dy)/l:0;t=max(0.0,min(1.0,t));return hypot(px-a.first-t*dx,py-a.second-t*dy);}
static double polyd(double x,double y,const vector<Pt>&p){bool in=false;double d=1e9;for(size_t i=0,j=p.size()-1;i<p.size();j=i++){if((p[i].second>y)!=(p[j].second>y)&&x<(p[j].first-p[i].first)*(y-p[i].second)/(p[j].second-p[i].second)+p[i].first)in=!in;d=min(d,segd(x,y,p[i],p[j]));}return in?0:d;}
template<class F> static void rpoly(const vector<Pt>&p,double r,F f){double x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(auto&q:p){x0=min(x0,q.first);x1=max(x1,q.first);y0=min(y0,q.second);y1=max(y1,q.second);}
 int a=max(0,(int)floor((x0-r)/G)),b=min(NX-1,(int)ceil((x1+r)/G)),c=max(0,(int)floor((y0-r)/G)),d=min(NY-1,(int)ceil((y1+r)/G));for(int y=c;y<=d;y++)for(int x=a;x<=b;x++)if(polyd(x*G,y*G,p)<r-1e-9)f(id(x,y));}
template<class F> static void rseg(Pt a,Pt b,double r,F f){int x0=max(0,(int)floor((min(a.first,b.first)-r)/G)),x1=min(NX-1,(int)ceil((max(a.first,b.first)+r)/G)),y0=max(0,(int)floor((min(a.second,b.second)-r)/G)),y1=min(NY-1,(int)ceil((max(a.second,b.second)+r)/G));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)if(segd(x*G,y*G,a,b)<r-1e-9)f(id(x,y));}
static inline void own(int16_t&c,int n){if(c==0)c=n+1;else if(c!=n+1)c=-1;}
static double cl(int n,double c){return max(c,n>=0?K[N[n].k].c:0.0);}
static void addhard(int n,int mask,const vector<Pt>&p,double cmin=0){ // fremdes Kupfer oder Sperrflaeche (n=-1 -> Besitzer 'mehrere')
 for(size_t k=0;k<K.size();k++){double r=K[k].h+max(cl(n,K[k].c),cmin)+EPS;rpoly(p,r,[&](int c){for(int l=0;l<NL;l++)if(mask>>l&1){auto&h=hard[k*NL+l][c];if(n<0)h=-1;else own(h,n);}});}
 for(int g=0;g<4;g++){double c=max(cl(n,VC[g]),cmin);rpoly(p,VR+c+EPS,[&](int q){if(n<0)vhard[g][q]=-1;else own(vhard[g][q],n);});}}
static void mark(int n,int s){Net&e=N[n];double h=K[e.k].h;for(auto&g:e.seg){for(size_t k=0;k<K.size();k++){double r=g.h+K[k].h+max(K[e.k].c,K[k].c)+EPS;auto&u=use_[k*NL+g.l];rseg(g.a,g.b,r,[&](int c){u[c]=(uint8_t)(u[c]+s);});}for(int q=0;q<4;q++)rseg(g.a,g.b,g.h+VR+max(K[e.k].c,VC[q])+EPS,[&](int c){vuse[q][c]=(uint8_t)(vuse[q][c]+s);});}
 (void)h;for(auto&v:e.via){for(size_t k=0;k<K.size();k++){double r=VR+K[k].h+max(K[e.k].c,K[k].c)+EPS;for(int l=0;l<NL;l++){auto&u=use_[k*NL+l];rseg(v.p,v.p,r,[&](int c){u[c]=(uint8_t)(u[c]+s);});}}for(int q=0;q<4;q++)rseg(v.p,v.p,max(2*VR+max(K[e.k].c,VC[q]),2*VD+HH)+EPS,[&](int c){vuse[q][c]=(uint8_t)(vuse[q][c]+s);});}}
// ---- A*
static const int DX[8]={1,1,0,-1,-1,-1,0,1},DY[8]={0,1,1,1,0,-1,-1,-1};
 // pd: Richtung 0-7, 8+l: Via von Lage l, -1 Start
static bool USEFS=false; // Nachtrag (Testpunkte): feste Leitungen des eigenen Netzes sind Startpunkte
static double PRES=0.5;static atomic<long> expd{0};
static bool okh(int n,int k,int l,int c){int16_t h=hard[k*NL+l][c];return (h==0||h==n+1)&&(!gapm[c]||N[n].isl);}
static inline bool okv(int n,int c,const vector<int16_t>&vself){int16_t h=vhard[vk(n)][c];return (h==0||h==n+1)&&vself[c]==0&&(!gapm[c]||N[n].isl);}
struct Q{uint32_t f;int n;};
// Ringpuffer aus Faechern statt Heap: Kosten sind ganzzahlig, f faellt nie unter den aktuellen Wert
struct Bucket{static const uint32_t M=(1u<<17)-1;vector<vector<Q>> b;uint32_t cur=0;size_t n=0;Bucket():b(M+1){}void clear(){if(n)for(auto&v:b)v.clear();n=0;cur=0;}void push(Q q){uint32_t f=max(q.f,cur);if(f>cur+M-1)f=cur+M-1;b[f&M].push_back(q);n++;}bool empty(){return n==0;}Q pop(){while(b[cur&M].empty())cur++;Q q=b[cur&M].back();b[cur&M].pop_back();n--;return q;}};
static bool astar(int n,const vector<array<int,2>>&src,const vector<char>&tgt,int tx0,int ty0,int tx1,int ty1,bool toplane,int wx0,int wy0,int wx1,int wy1,vector<array<int,3>>&path,bool tpmode){
 Net&e=N[n];int k=e.k,vkn=vk(n);size_t C=(size_t)NX*NY;Nd*ND=X->nd.data();auto&stamp=X->stamp;auto&vself=X->vself;stamp++;auto hf=[&](int x,int y)->uint32_t{if(toplane)return 0;int dx=max(0,max(tx0-x,x-tx1)),dy=max(0,max(ty0-y,y-ty1));return (12*(dx+dy)-7*min(dx,dy));};auto&hf0=hf;struct E{long n=0;~E(){expd+=n;}}exg;long&ex=exg.n;Bucket&q=*X->bq;q.clear();{uint32_t m=~0u;for(auto&s:src)m=min(m,hf0(s[1]%NX,s[1]/NX));q.cur=src.empty()?0:m;}const int LC[3]={11,10,10};
 
 for(auto&s:src){size_t i=(size_t)s[0]*C+s[1];ND[i]={0,stamp,-1,0};q.push({hf(s[1]%NX,s[1]/NX),(int)i});}
 while(!q.empty()){Q t=q.pop();size_t i=t.n;int l=i/C,c=i%C,x=c%NX,y=c/NX;if(ND[i].c)continue;ND[i].c=1;uint32_t g=ND[i].g;ex++;
  bool goal=toplane?((ND[i].d>=8&&onpl(c,e.plane))||(tpmode&&tgt[i]!=0)):(tgt[i]!=0);
  if(goal){path.clear();while(true){path.push_back({(int)(i%C)%NX,(int)(i%C)/NX,(int)(i/C)});int d=ND[i].d;if(d<0)break;if(d>=8)i=(size_t)(d-8)*C+i%C;else i=i-DX[d]-DY[d]*NX;}reverse(path.begin(),path.end());return true;}
  int pdir=ND[i].d;
  for(int d=0;d<8;d++){int nx=x+DX[d],ny=y+DY[d];if(nx<wx0||ny<wy0||nx>wx1||ny>wy1)continue;int nc=id(nx,ny);if(!okh(n,k,l,nc))continue;int turn=0;if(pdir>=0&&pdir<8){int a=abs(d-pdir);a=min(a,8-a);if(a>2)continue;turn=a==0?0:a==1?12:60;}
   int b=(d&1)?14:10;double lc=LC[l];if(l==1&&(d==2||d==6))lc*=1.25;if(l==2&&(d==0||d==4))lc*=1.12;double cost=b*lc/10+turn+hist[l][nc]*(b/10.0);if(l==1&&own2[nc]&&own2[nc]!=n+1)cost+=b*2.5;if(spalt[nc])cost+=b*4;uint8_t u=use_[k*NL+l][nc];if(u)cost+=b*PRES*min<int>(u,3);
   uint32_t ng=g+(uint32_t)cost;size_t ni=(size_t)l*C+nc;if(ND[ni].s!=stamp||(!ND[ni].c&&ng<ND[ni].g)){ND[ni]={ng,stamp,(int8_t)d,0};q.push({ng+hf(nx,ny),(int)ni});}}
  bool nearv=false;if(e.mask!=1&&okv(n,c,vself)){size_t j=i;for(int s=0;s<9;s++){int d=ND[j].d;if(d<0)break;if(d>=8){int cc=j%C;nearv=hypot((cc%NX-x)*G,(cc/NX-y)*G)<2*VD+HH+.01;break;}j=j-DX[d]-DY[d]*NX;}}
  if(e.mask!=1&&!nearv&&okv(n,c,vself)){double cost=toplane&&!tpmode?6:70;if(vuse[vkn][c])cost+=60*PRES*min<int>(vuse[vkn][c],3);cost+=viah[c]*6;for(int m=0;m<NL;m++)if(m!=l&&(e.mask>>m&1||toplane)){if(!toplane&&!okh(n,k,m,c))continue;size_t ni=(size_t)m*C+c;uint32_t ng=g+(uint32_t)cost;if(ND[ni].s!=stamp||(!ND[ni].c&&ng<ND[ni].g)){ND[ni]={ng,stamp,(int8_t)(8+l),0};q.push({ng+hf(x,y),(int)ni});}}}
 }return false;}
// ---- exakte Pruefung eines Segments gegen harte Hindernisse und (optional) fremde Belegung
static bool freeseg(int n,int l,Pt a,Pt b,bool soft){int k=N[n].k;double L=hypot(b.first-a.first,b.second-a.second);int m=max(1,(int)ceil(L/0.05));for(int i=0;i<=m;i++){double x=a.first+(b.first-a.first)*i/m,y=a.second+(b.second-a.second)*i/m;int c=id(min(NX-1,max(0,(int)lround(x/G))),min(NY-1,max(0,(int)lround(y/G))));if(!okh(n,k,l,c))return false;if(soft&&use_[k*NL+l][c])return false;}return true;}
static double usecost(int n,int l,Pt a,Pt b){int k=N[n].k;double L=hypot(b.first-a.first,b.second-a.second),s=0;int m=max(1,(int)ceil(L/0.1));for(int i=0;i<=m;i++){double x=a.first+(b.first-a.first)*i/m,y=a.second+(b.second-a.second)*i/m;s+=use_[k*NL+l][id(min(NX-1,max(0,(int)lround(x/G))),min(NY-1,max(0,(int)lround(y/G))))]>0;}return s;}
static Pt isec(Pt a,Pt da,Pt b,Pt db){double det=da.first*(-db.second)+db.first*da.second;double rx=b.first-a.first,ry=b.second-a.second;double t=(rx*(-db.second)+db.first*ry)/det;return {a.first+t*da.first,a.second+t*da.second};}
// Eckpunkt liegt in einem eigenen Pad oder Via, aber nicht auf dessen Mitte (Regel off_centre_end)
static bool inown(int n,int l,Pt p){Net&e=N[n];for(int i:e.pads){Pad&q=P[i];if((q.mask>>l&1)&&fabs(p.first-q.cx)<8&&fabs(p.second-q.cy)<8&&polyd(p.first,p.second,q.poly)<2e-3)return true;}for(auto&v:e.via)if(hypot(p.first-v.p.first,p.second-v.p.second)<VR+2e-3)return true;for(auto&v:e.fv)if(hypot(p.first-v.p.first,p.second-v.p.second)<0.4+2e-3)return true;return false;}
static vector<Pt> conn(Pt a,Pt b,int mode){double dx=b.first-a.first,dy=b.second-a.second,ax=fabs(dx),ay=fabs(dy);vector<Pt> o={a};if(ax<1e-6||ay<1e-6||fabs(ax-ay)<1e-6){if(mode)return {};o.push_back(b);return o;}double m=min(ax,ay),sx=dx>0?1:-1,sy=dy>0?1:-1,s=max(ax,ay)-m;bool h=ax>ay;
 if(mode==0)o.push_back(h?Pt{a.first+sx*s,a.second}:Pt{a.first,a.second+sy*s});else if(mode==1)o.push_back({a.first+sx*m,a.second+sy*m});else if(mode==2){Pt p=h?Pt{a.first+sx*s/2,a.second}:Pt{a.first,a.second+sy*s/2};o.push_back(p);o.push_back({p.first+sx*m,p.second+sy*m});}else{Pt p={a.first+sx*m/2,a.second+sy*m/2};o.push_back(p);o.push_back(h?Pt{p.first+sx*s,p.second}:Pt{p.first,p.second+sy*s});}o.push_back(b);return o;}
static int dirof(Pt a,Pt b){double w=atan2(b.second-a.second,b.first-a.first)*1.2732395447351628;return ((int)lround(w)+8)%8;}
// Lauf auf einer Lage: Rasterpunkte -> oktilineare Linien (dynamische Programmierung). Enden exakt auf A und B, Zwischenstuecke mindestens 3 x Breite, keine spitzen Ecken.
static vector<Pt> fit(int n,int l,const vector<Pt>&r,bool aA,bool aB){Pt A=r.front(),B=r.back();double w3=6*K[N[n].k].h+.004;vector<Pt> pts={A};double acc=0;
 for(size_t i=1;i+1<r.size();i++){Pt u={r[i].first-r[i-1].first,r[i].second-r[i-1].second},v={r[i+1].first-r[i].first,r[i+1].second-r[i].second};acc+=hypot(u.first,u.second);bool c=fabs(u.first*v.second-u.second*v.first)>1e-9;if(c||acc>0.75){pts.push_back(r[i]);acc=0;}}
 pts.push_back(B);int m=pts.size();if(m==2&&hypot(A.first-B.first,A.second-B.second)<1e-6)return {A};
 struct S{double c=1e18;int i=-1,d=-1,q=-1;};vector<array<S,9>> D(m);D[0][8].c=0;int span=m>150?25:45;vector<char> own(m,0);for(int i=1;i+1<m;i++)own[i]=inown(n,l,pts[i])||(aA&&hypot(pts[i].first-A.first,pts[i].second-A.second)<VR+.06)||(aB&&hypot(pts[i].first-B.first,pts[i].second-B.second)<VR+.06);
 for(int i=0;i+1<m;i++){bool any=false;for(auto&s:D[i])any=any||s.c<1e17;if(!any)continue;for(int j=i+1;j<m&&j<=i+span;j++)for(int q=0;q<4;q++){auto p=conn(pts[i],pts[j],q);if(p.size()<2)continue;double c=0;bool bad=false;
    for(size_t z=0;z+1<p.size();z++){double L=hypot(p[z+1].first-p[z].first,p[z+1].second-p[z].second);if(L<1e-6){bad=true;break;}c+=L;bool a0=z==0&&i==0&&aA,a1=z+2==p.size()&&j==m-1&&aB;if(L<w3&&!a0&&!a1&&z>0)c+=40;if(!freeseg(n,l,p[z],p[z+1],false)){if(j>i+1){bad=true;break;}c+=1e6;}c+=usecost(n,l,p[z],p[z+1])*max(15.0,PRES*12);if(z){int t=abs(dirof(p[z-1],p[z])-dirof(p[z],p[z+1]));t=min(t,8-t);c+=t==1?.5:t==2?2:300;if(inown(n,l,p[z])||(aA&&hypot(p[z].first-A.first,p[z].second-A.second)<VR+.06)||(aB&&hypot(p[z].first-B.first,p[z].second-B.second)<VR+.06))c+=40;}}
    if(bad)continue;double L0=hypot(p[1].first-p[0].first,p[1].second-p[0].second);int f=dirof(p[0],p[1]),g=dirof(p[p.size()-2],p.back());
    for(int d=0;d<9;d++){double b=D[i][d].c;if(b>1e17)continue;double e=b+c;if(d<8){int t=abs(d-f);t=min(t,8-t);e+=t==0?0:t==1?.5:t==2?2:t==3?300:2000;if(t&&own[i])e+=40;if(t&&L0<w3&&!(p.size()==2&&j==m-1&&aB))e+=40;}else if(L0<w3&&!aA&&!(p.size()==2&&j==m-1&&aB))e+=40;if(e<D[j][g].c)D[j][g]={e,i,d,q};}}}
 int d=0;for(int k=1;k<8;k++)if(D[m-1][k].c<D[m-1][d].c)d=k;vector<Pt> o;int j=m-1;if(D[j][d].c>1e17)return {A,B};vector<vector<Pt>> ps;while(j>0){S s=D[j][d];ps.push_back(conn(pts[s.i],pts[j],s.q));j=s.i;d=s.d;}
 for(size_t k=ps.size();k-->0;)for(auto&p:ps[k]){if(!o.empty()&&hypot(p.first-o.back().first,p.second-o.back().second)<1e-6)continue;if(o.size()>1&&dirof(o[o.size()-2],o.back())==dirof(o.back(),p)){o.back()=p;continue;}o.push_back(p);}return o;}
static double hy(Pt a,Pt b){return hypot(a.first-b.first,a.second-b.second);}
static Pt dv(int d){static const double q=sqrt(.5);static const Pt D[8]={{1,0},{q,q},{0,1},{-q,q},{-1,0},{-q,-q},{0,-1},{q,-q}};return D[d&7];}
static double crs(Pt a,Pt b){return a.first*b.second-a.second*b.first;}
// Bewertung eines Laufs nach den Geometrieregeln: Laenge, Knicke, kurze Stuecke, Knicke in eigenen Pads oder Vias, Abstandsverletzungen. viol zaehlt Regelverstoesse.
static double pcost(int n,int l,const vector<Pt>&o,bool aA,bool aB,int&viol,double lim=1e18){double w3=6*K[N[n].k].h+.004,c=0;viol=0;size_t m=o.size();for(size_t z=0;z+1<m;z++){double L=hy(o[z],o[z+1]);c+=L;if(L<w3&&!(z==0&&aA)&&!(z+2==m&&aB)){c+=60;viol++;}if(z){double d=dirof(o[z-1],o[z])-dirof(o[z],o[z+1]);int t=abs((int)d);t=min(t,8-t);c+=t<=1?.5:t==2?3:1000;if(t>2)viol++;}}
 if(c>=lim)return c;for(size_t z=1;z+1<m;z++)if((aA&&hy(o[z],o[0])<VR+.03)||(aB&&hy(o[z],o[m-1])<VR+.03)||inown(n,l,o[z])){c+=100;viol++;}
 if(c>=lim)return c;for(size_t z=0;z+1<m;z++){if(!freeseg(n,l,o[z],o[z+1],false))c+=5000;if(c>=lim)return c;c+=usecost(n,l,o[z],o[z+1])*max(30.0,PRES*12);}return c;}
static vector<Pt> improve(int n,int l,vector<Pt> o,bool aA,bool aB,const Seg*SA=nullptr,const Seg*SB=nullptr){for(int it=0;it<3;it++){int v;double best=pcost(n,l,o,aA,aB,v);if(!v)return o;vector<Pt> bo;Pt a=o.front(),b=o.back();
   // Ende auf eigener Leitung: andere Abzweigpunkte versuchen (nicht naeher als 0,6 mm an deren Enden)
   auto alt=[&](const Seg*S,Pt p){vector<Pt> r;if(!S)return r;double L=hy(S->a,S->b);if(L<.3)return r;Pt s={(S->b.first-S->a.first)/L,(S->b.second-S->a.second)/L};double t0=(p.first-S->a.first)*s.first+(p.second-S->a.second)*s.second;for(double t=max(0.0,t0-3);t<=min(L,t0+3);t+=.1)r.push_back({S->a.first+t*s.first,S->a.second+t*s.second});return r;};
   auto tryp=[&](const vector<Pt>&p){int w;double c=pcost(n,l,p,aA,aB,w,best);if(c<best-1e-6){best=c;bo=p;}};
   for(int side=0;side<2;side++)for(Pt q:alt(side?SB:SA,side?b:a)){Pt p=side?a:b;if(hy(p,q)>8)continue;for(int m=0;m<4;m++){auto c=conn(p,q,m);if(c.size()<2)continue;if(!side)reverse(c.begin(),c.end());tryp(c);}
     vector<Pt> r=o;if(!side)reverse(r.begin(),r.end());size_t k=r.size();if(k>2)for(size_t j=k-1;j-->1&&j+4>k;)for(int m=0;m<4;m++){auto c=conn(r[j],q,m);if(c.size()<2)continue;vector<Pt> w(r.begin(),r.begin()+j);w.insert(w.end(),c.begin(),c.end());if(w.size()>2){vector<Pt> z={w[0]};for(size_t i=1;i+1<w.size();i++)if(dirof(z.back(),w[i])!=dirof(w[i],w[i+1]))z.push_back(w[i]);z.push_back(w.back());w=z;}if(!side)reverse(w.begin(),w.end());tryp(w);}}
   double D=hy(a,b);if(D<8)for(int u1=0;u1<8;u1++)for(int s2:{-2,-1,1,2})for(int s3:{-2,-1,0,1,2}){Pt d1=dv(u1),d2=dv(u1+s2+8),d3=dv(u1+s2+s3+16);if(s3==0){Pt q={b.first-a.first,b.second-a.second};double det=crs(d1,d2);double t1=crs(q,d2)/det,t2=crs(d1,q)/det;if(t1>.1&&t2>.1)tryp({a,{a.first+t1*d1.first,a.second+t1*d1.second},b});continue;}
     for(double t1=.2;t1<D+1.5;t1+=.1){Pt c1={a.first+t1*d1.first,a.second+t1*d1.second},q={b.first-c1.first,b.second-c1.second};double det=crs(d2,d3);double t2=crs(q,d3)/det,t3=crs(d2,q)/det;if(t2<.1||t3<.1||t1+t2+t3>D*1.8+2)continue;tryp({a,c1,{c1.first+t2*d2.first,c1.second+t2*d2.second},b});}}
   for(int side=0;side<2;side++){vector<Pt> r=o;if(side)reverse(r.begin(),r.end());size_t m=r.size();for(size_t j=1;j+1<m&&j<6;j++){int sd=dirof(r[j],r[j+1]);Pt s=dv(sd);for(int u1=0;u1<8;u1++)for(int s2:{-2,-1,0,1,2}){int u2=(u1+s2+8)%8;int x=abs(u2-sd);x=min(x,8-x);if(x==0||x>2)continue;Pt d1=dv(u1),d2=dv(u2);double T=s2?8:.15;for(double t1=s2?.2:.1;t1<T;t1+=.1){Pt c1={r[0].first+t1*d1.first,r[0].second+t1*d1.second};Pt q={r[j].first-c1.first,r[j].second-c1.second};double det=crs(d2,s);double t2=crs(q,s)/det;if(t2<.1||t2>10)continue;Pt c2={c1.first+t2*d2.first,c1.second+t2*d2.second};double rest=(r[j+1].first-c2.first)*s.first+(r[j+1].second-c2.second)*s.second;if(rest<.05)continue;vector<Pt> p={r[0]};if(s2)p.push_back(c1);p.push_back(c2);for(size_t z=j+1;z<m;z++)p.push_back(r[z]);if(side)reverse(p.begin(),p.end());tryp(p);}}}}
   if(bo.empty())return o;o=bo;}return o;}
struct End{Pt p;int kind;Seg s;}; // 0 fest (Pad-/Viamitte), 1 gleitet auf eigener Leitung s, 2 neues Via, verschiebbar
static Pt projl(Pt x,Pt o,Pt d){double t=(x.first-o.first)*d.first+(x.second-o.second)*d.second;return {o.first+t*d.first,o.second+t*d.second};}
// Weg aus Laeufen je Lage exakt an die Enden legen: Linien behalten ihre Richtung, Knicke und Vias wandern um hoechstens einen halben Rasterschritt mit
static void exact(int n,const vector<int>&lay,const vector<vector<Pt>>&g,End&A,End&B,vector<Seg>&out,vector<Pt>&nodes){int R=lay.size();double w=2*K[N[n].k].h;vector<Pt> pos(R+1);vector<char> fx(R+1,0);vector<vector<int>> D(R);
 for(int i=0;i<R;i++){pos[i]=g[i].front();pos[i+1]=g[i].back();for(size_t z=0;z+1<g[i].size();z++)D[i].push_back(dirof(g[i][z],g[i][z+1]));}
 if(A.kind==0){pos[0]=A.p;fx[0]=1;}if(B.kind==0){pos[R]=B.p;fx[R]=1;}
 auto sl=[&](End&e){double dx=e.s.b.first-e.s.a.first,dy=e.s.b.second-e.s.a.second,L=hypot(dx,dy);return Pt{dx/L,dy/L};};
 if(R>1&&D[0].empty()){if(A.kind==1)pos[0]=projl(pos[0],A.s.a,sl(A));pos[1]=pos[0];fx[0]=fx[1]=1;}
 if(R>1&&D[R-1].empty()){if(B.kind==1)pos[R]=projl(pos[R],B.s.a,sl(B));pos[R-1]=pos[R];fx[R]=fx[R-1]=1;}
 for(int i=0;i+1<=R-1;i++)if(D[i].size()==1&&!fx[i+1]&&!(i==0&&A.kind==1&&!fx[0]))pos[i+1]=projl(pos[i+1],pos[i],dv(D[i][0]));
 if(D[R-1].size()==1&&R>=1){Pt d=dv(D[R-1][0]);if(!fx[R]&&B.kind==2&&!(R==1&&A.kind==1&&!fx[0]))pos[R]=projl(pos[R],pos[R-1],d);
  else if(fx[R]&&R>1&&!fx[R-1]){if(D[R-2].size()==1&&fabs(crs(dv(D[R-2][0]),d))>.1&&!(R==2&&A.kind==1&&!fx[0]))pos[R-1]=isec(pos[R-2],dv(D[R-2][0]),pos[R],d);else if(D[R-2].size()!=1||(R==2&&A.kind==1&&!fx[0]))pos[R-1]=projl(pos[R-1],pos[R],d);}}
 auto slide=[&](End&e,int node,Pt o,Pt d){Pt s=sl(e),g0=pos[node],p=projl(g0,e.s.a,s);if(fabs(crs(s,d))>.1){Pt q=isec(o,d,e.s.a,s);if(hypot(q.first-g0.first,q.second-g0.second)<.25)p=q;}double L=hypot(e.s.b.first-e.s.a.first,e.s.b.second-e.s.a.second),t=(p.first-e.s.a.first)*s.first+(p.second-e.s.a.second)*s.second;t=max(0.0,min(L,t));pos[node]={e.s.a.first+t*s.first,e.s.a.second+t*s.second};};
 if(A.kind==1&&!fx[0]&&!D[0].empty())slide(A,0,D[0].size()==1?pos[1]:g[0].front(),dv(D[0][0]));
 if(B.kind==1&&!fx[R]&&!D[R-1].empty())slide(B,R,D[R-1].size()==1?pos[R-1]:g[R-1].back(),dv(D[R-1].back()));
 for(int i=0;i<R;i++){int m=D[i].size(),l=lay[i];if(!m)continue;Pt a=pos[i],b=pos[i+1];vector<Pt> o={a};bool ok=true;
  if(m==1){Pt d=dv(D[i][0]);double L=hypot(b.first-a.first,b.second-a.second),off=(b.first-a.first)*-d.second+(b.second-a.second)*d.first;if(fabs(off)>.0075*L){ // Versatz quer zur Linie: trapezfoermige Ausbuchtung, Knicke ausserhalb der Pads
     double best=1e18;vector<Pt> bo;for(int sd:{1,7})for(double q=.25;q<L*.75;q+=.1){Pt u=dv((D[i][0]+sd)%8),v=dv((D[i][0]+8-sd)%8);double sg=sd==1?1:-1,qb=q-sg*off/sqrt(.5);if(qb<.2)continue;Pt c1={a.first+u.first*q,a.second+u.second*q},c2={b.first-v.first*qb,b.second-v.second*qb};double mid=(c2.first-c1.first)*d.first+(c2.second-c1.second)*d.second;if(mid<0)continue;double c=q*2+(mid<3*w&&mid>1e-6?40:0)+(inown(n,l,c1)?40:0)+(inown(n,l,c2)?40:0);if(!freeseg(n,l,a,c1,false)||!freeseg(n,l,c1,c2,false)||!freeseg(n,l,c2,b,false))c+=5000;c+=(usecost(n,l,a,c1)+usecost(n,l,c1,c2)+usecost(n,l,c2,b))*30;if(c<best){best=c;bo={c1,c2};}}
     if(best<1e17)for(auto&p:bo)o.push_back(p);else ok=false;}}
  else for(int z=1;z<m;z++){Pt o1=z==1?a:g[i][z-1],o2=z==m-1?b:g[i][z];if(fabs(crs(dv(D[i][z-1]),dv(D[i][z])))<.1){ok=false;break;}o.push_back(isec(o1,dv(D[i][z-1]),o2,dv(D[i][z])));}
  o.push_back(b);if(ok&&m>1)for(size_t z=0;z+1<o.size();z++){Pt d=dv(D[i][z]);if((o[z+1].first-o[z].first)*d.first+(o[z+1].second-o[z].second)*d.second<-1e-6)ok=false;}
  if(!ok){o={a};for(size_t z=1;z+1<g[i].size();z++)o.push_back(g[i][z]);o.push_back(b);vector<Pt> q={a};for(size_t z=0;z+1<o.size();z++){auto c=conn(o[z],o[z+1],0);if(c.size()<2)c=conn(o[z],o[z+1],1);for(size_t y=1;y<c.size();y++)q.push_back(c[y]);}o=q;}
  {vector<Pt> q;for(auto&p:o)if(q.empty()||hy(q.back(),p)>1e-6)q.push_back(p);if(q.size()>1){bool sa=i==0&&A.kind==1,sb=i+1==R&&B.kind==1;o=improve(n,l,q,!sa,!sb,sa?&A.s:nullptr,sb?&B.s:nullptr);if(sa)pos[0]=o.front();if(sb)pos[R]=o.back();}}
  for(size_t z=0;z+1<o.size();z++)if(hypot(o[z].first-o[z+1].first,o[z].second-o[z+1].second)>1e-6)out.push_back({o[z],o[z+1],l,K[N[n].k].h});}
 A.p=pos[0];B.p=pos[R];nodes=pos;}
static Pt snap(int c){return {(c%NX)*G,(c/NX)*G};}
static bool inarea(int n,const Pad&p){for(auto&z:Z)if(z.kind==0&&z.net==n&&(z.mask&p.mask)&&polyd(p.cx,p.cy,z.p)==0)return true;return false;}
static bool routenet(int n,int margin){auto&vself=X->vself;Net&e=N[n];e.seg.clear();e.via.clear();e.fail=false;size_t C=(size_t)NX*NY;int m=e.pads.size();if(e.pl.empty())e.pl.assign(m,0);
 for(int i=0;i<m;i++)if(P[e.pads[i]].drill>0||true){Pad&p=P[e.pads[i]];if(p.hole)continue;}
 // vself: eigene Pads und Loecher fuer Vias sperren
 vector<int> vs;auto selfb=[&](Pt a,Pt b,double r){rseg(a,b,r,[&](int c){if(!vself[c]){vself[c]=1;vs.push_back(c);}});};
 for(int i:e.pads){Pad&p=P[i];if(p.drill>0)selfb({p.cx,p.cy},{p.cx,p.cy},p.drill/2+VD+HH);rpoly(p.poly,VR+0.05,[&](int c){if(!vself[c]){vself[c]=1;vs.push_back(c);}});}
 vector<vector<array<int,2>>> cell(m);for(int i=0;i<m;i++){Pad&p=P[e.pads[i]];int c=id((int)lround(p.cx/G),(int)lround(p.cy/G));for(int l=0;l<NL;l++)if((p.mask>>l&1)&&(e.mask>>l&1))cell[i].push_back({l,c});}
 vector<int> comp(m);bool ok=true;auto&tgt=X->tgt;
 vector<array<int,3>> path;auto commit=[&](End A,End&B){vector<int> lay;vector<vector<Pt>> g,raw;size_t i=0;while(i<path.size()){size_t j=i;vector<Pt> run;while(j<path.size()&&path[j][2]==path[i][2]){run.push_back({path[j][0]*G,path[j][1]*G});j++;}
    lay.push_back(path[i][2]);raw.push_back(run);i=j;}
   {int R=raw.size();auto str=[&](int l,Pt a,Pt b){auto c=conn(a,b,0);return c.size()==2&&hy(a,b)>.3&&freeseg(n,l,a,b,false)&&usecost(n,l,a,b)==0;};for(int z=1;z<=R;z++){if(z==R&&B.kind!=2)break;Pt v=raw[z-1].back();bool hv=false;for(auto&w:e.via)if(hy(w.p,v)<.08)hv=true;for(auto&w:e.fv)if(hy(w.p,v)<.08)hv=true;if(hv)continue;Pt a=raw[z-1].front(),b=z<R?raw[z].back():v;double best=1e9;Pt bv=v;for(int dx=-3;dx<=3;dx++)for(int dy=-3;dy<=3;dy++){Pt u={v.first+dx*G,v.second+dy*G};int c=id((int)lround(u.first/G),(int)lround(u.second/G));if((dx||dy)&&(!okv(n,c,vself)||vuse[vk(n)][c]))continue;if((dx||dy)&&z==R&&!onpl(c,e.plane))continue;double s=hypot(dx,dy)*.4;if(raw[z-1].size()>1&&!str(lay[z-1],a,u))s+=10;if(z<R&&raw[z].size()>1&&!str(lay[z],u,b))s+=10;if(s<best){best=s;bv=u;}}
      if(hy(bv,v)>1e-6){raw[z-1].back()=bv;if(raw[z-1].size()==1)raw[z-1].insert(raw[z-1].begin(),v);if(z<R){if(raw[z].size()==1)raw[z].push_back(v);raw[z].front()=bv;}
        if(str(lay[z-1],a,bv))raw[z-1]={a,bv};if(z<R&&str(lay[z],bv,b))raw[z]={bv,b};}}}
   for(size_t z=0;z<raw.size();z++){auto run=raw[z];size_t i=z,j=z+1;if(run.size()>1)run=fit(n,lay[z],run,i>0||A.kind==0,j<raw.size()||B.kind!=1);g.push_back(run);}
   vector<Seg> o;vector<Pt> nd;exact(n,lay,g,A,B,o,nd);for(auto&s:o)e.seg.push_back(s);
   for(size_t z=1;z+1<nd.size();z++){Pt v=nd[z];bool have=false;for(auto&w:e.via)if(hypot(w.p.first-v.first,w.p.second-v.second)<1e-6)have=true;if(!have){e.via.push_back({v});selfb(v,v,2*VD+HH);}}};
 auto pad0=[&](const Pad&p){return End{{p.cx,p.cy},0,{}};};
 // Ende auf eigenem Kupfer: Via, Pad oder gleitend auf einer Leitung
 auto onown=[&](int l,Pt v)->End{for(auto&w:e.via)if(hypot(w.p.first-v.first,w.p.second-v.second)<.08)return {w.p,0,{}};for(auto&w:e.fv)if(hypot(w.p.first-v.first,w.p.second-v.second)<.08)return {w.p,0,{}};for(int z:e.pads){Pad&q=P[z];if((q.mask>>l&1)&&hypot(q.cx-v.first,q.cy-v.second)<.08)return {{q.cx,q.cy},0,{}};}
   double b2=1e9;End r{v,0,{}};for(auto*S:{&e.seg,&e.fs})for(auto&g:*S)if(g.l==l){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);if(L<1e-9)continue;for(Pt q:{g.a,g.b})if(hypot(q.first-v.first,q.second-v.second)<.06&&inown(n,l,q)){return {q,0,{}};}double d=segd(v.first,v.second,g.a,g.b);if(d<b2){b2=d;r={v,1,g};}}return r;};
 if(e.plane>0){ // jeder SMD-Pad einzeln zur Flaeche; Pads, die schon Loecher haben, sind verbunden
  for(int i=0;i<m;i++){Pad&p=P[e.pads[i]];if(p.drill>0&&onpl(id((int)lround(p.cx/G),(int)lround(p.cy/G)),e.plane))continue;if(inarea(n,p))continue;{bool q=false;for(int z:e.pads)if(z!=e.pads[i]&&(P[z].mask&p.mask)&&hypot(P[z].poly[0].first-P[z].cx,P[z].poly[0].second-P[z].cy)>hypot(p.poly[0].first-p.cx,p.poly[0].second-p.cy)+.05&&polyd(p.cx,p.cy,P[z].poly)==0)q=true;if(q)continue;}{bool q=false;for(auto&g:e.fs)if((p.mask>>g.l&1)&&(hypot(g.a.first-p.cx,g.a.second-p.cy)<.02||hypot(g.b.first-p.cx,g.b.second-p.cy)<.02))q=true;if(q)continue;}
   // vorhandenes eigenes Via in der Naehe darf mitbenutzt werden: Ziel = Zellen eigener Vias
   vector<array<int,2>> src=cell[i];int x=(int)lround(p.cx/G),y=(int)lround(p.cy/G);bool got=false;for(auto&v:e.via){if(hypot(v.p.first-p.cx,v.p.second-p.cy)<1.6){int c=id((int)lround(v.p.first/G),(int)lround(v.p.second/G));for(int l=0;l<NL;l++)tgt[l*C+c]=1;vector<array<int,3>> q;if(astar(n,src,tgt,c%NX,c/NX,c%NX,c/NX,false,x-22,y-22,x+22,y+22,q,false)&&q.size()<26&&all_of(q.begin(),q.end(),[&](const array<int,3>&w){return w[2]==q[0][2]&&use_[e.k*NL+w[2]][id(w[0],w[1])]==0;})){path=q;End E{v.p,0,{}};commit(pad0(p),E);got=true;}for(int l=0;l<NL;l++)tgt[l*C+c]=0;if(got)break;}}
   if(got)continue;int w=60;if(!astar(n,src,tgt,0,0,0,0,true,max(0,x-w),max(0,y-w),min(NX-1,x+w),min(NY-1,y+w),path,false)){
     vector<size_t> tc;auto T=[&](int l,double x,double y){size_t z=(size_t)l*C+id((int)lround(x/G),(int)lround(y/G));if(!tgt[z]){tgt[z]=1;tc.push_back(z);}};
     for(auto&g:e.seg){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);int q=(int)ceil(L/G);for(int j=0;j<=q;j++)T(g.l,g.a.first+(g.b.first-g.a.first)*j/max(1,q),g.a.second+(g.b.second-g.a.second)*j/max(1,q));}for(auto&q:e.via)for(int l=0;l<NL;l++)T(l,q.p.first,q.p.second);
     if(e.dead.count(i)){ok=false;for(size_t z:tc)tgt[z]=0;continue;}bool r=astar(n,src,tgt,0,0,0,0,true,0,0,NX-1,NY-1,path,true);if(!r){e.dead.insert(i);printf("  %s: Pad bei %.2f %.2f nicht erreichbar\n",e.name.c_str(),p.cx,p.cy);}int ec=r?id(path.back()[0],path.back()[1]):0,el=r?path.back()[2]:0;bool onseg=r&&tgt[(size_t)el*C+ec];for(size_t z:tc)tgt[z]=0;if(!r){ok=false;continue;}
     Pt v=snap(ec);if(onseg){End E=onown(el,v);commit(pad0(p),E);continue;}
     if(path.size()>1&&path[path.size()-1][0]==path[path.size()-2][0]&&path[path.size()-1][1]==path[path.size()-2][1])path.pop_back();End E{v,2,{}};commit(pad0(p),E);v=E.p;e.via.push_back({v});selfb(v,v,2*VD+HH);continue;}
   Pt v={path.back()[0]*G,path.back()[1]*G};if(path.size()>1&&path[path.size()-1][0]==path[path.size()-2][0]&&path[path.size()-1][1]==path[path.size()-2][1])path.pop_back();End E{v,2,{}};commit(pad0(p),E);v=E.p;e.via.push_back({v});selfb(v,v,2*VD+HH);}
 }else if(m>1){vector<char> in(m,0);int left=m;for(int i=0;i<m;i++){Pad&p=P[e.pads[i]];bool q=inarea(n,p);for(auto&g:e.fs)if((p.mask>>g.l&1)&&(hypot(g.a.first-p.cx,g.a.second-p.cy)<.02||hypot(g.b.first-p.cx,g.b.second-p.cy)<.02))q=true;if(q){in[i]=1;left--;}}
  if(left==m){in[0]=1;left--;}
  auto same=[&](int a,int b){return hypot(P[e.pads[a]].cx-P[e.pads[b]].cx,P[e.pads[a]].cy-P[e.pads[b]].cy)<1e-6;};
  while(left>0){vector<array<int,2>> src;for(int i=0;i<m;i++)if(in[i])for(auto&c:cell[i])src.push_back(c);for(auto&g:e.seg){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);int q=(int)ceil(L/G);for(int i=0;i<=q;i++){double x=g.a.first+(g.b.first-g.a.first)*i/max(1,q),y=g.a.second+(g.b.second-g.a.second)*i/max(1,q);src.push_back({g.l,id((int)lround(x/G),(int)lround(y/G))});}}
   if(USEFS)for(auto&g:e.fs){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);int q=(int)ceil(L/G);for(int i=0;i<=q;i++)src.push_back({g.l,id((int)lround((g.a.first+(g.b.first-g.a.first)*i/max(1,q))/G),(int)lround((g.a.second+(g.b.second-g.a.second)*i/max(1,q))/G))});}
   for(auto&v:e.fv)for(int l=0;l<NL;l++)if(e.mask>>l&1)src.push_back({l,id((int)lround(v.p.first/G),(int)lround(v.p.second/G))});for(auto&v:e.via)for(int l=0;l<NL;l++)if(e.mask>>l&1)src.push_back({l,id((int)lround(v.p.first/G),(int)lround(v.p.second/G))});
   int x0=1e9,y0=1e9,x1=-1,y1=-1,sx0=1e9,sy0=1e9,sx1=-1,sy1=-1;for(int i=0;i<m;i++){int c=cell[i].empty()?-1:cell[i][0][1];if(c<0)continue;if(!in[i]){for(auto&q:cell[i])tgt[(size_t)q[0]*C+q[1]]=1;x0=min(x0,c%NX);x1=max(x1,c%NX);y0=min(y0,c/NX);y1=max(y1,c/NX);}}
   for(auto&s:src){sx0=min(sx0,s[1]%NX);sx1=max(sx1,s[1]%NX);sy0=min(sy0,s[1]/NX);sy1=max(sy1,s[1]/NX);}
   bool r=false;for(int mg:{margin,margin*4,2500}){r=astar(n,src,tgt,x0,y0,x1,y1,false,max(0,min(x0,sx0)-mg),max(0,min(y0,sy0)-mg),min(NX-1,max(x1,sx1)+mg),min(NY-1,max(y1,sy1)+mg),path,false);if(r)break;}
   for(int i=0;i<m;i++)for(auto&q:cell[i])tgt[(size_t)q[0]*C+q[1]]=0;
   if(!r){ok=false;break;}
   int ec=id(path.back()[0],path.back()[1]),sc=id(path[0][0],path[0][1]),hit=-1;for(int i=0;i<m;i++)if(!in[i])for(auto&q:cell[i])if(q[1]==ec&&q[0]==path.back()[2])hit=i;
   End A{},B=pad0(P[e.pads[hit]]);bool sp=false;for(int i=0;i<m&&!sp;i++)if(in[i])for(auto&q:cell[i])if(q[1]==sc&&q[0]==path[0][2]&&!sp){A=pad0(P[e.pads[i]]);sp=true;}
   if(!sp)A=onown(path[0][2],snap(sc));commit(A,B);in[hit]=1;left--;for(int i=0;i<m;i++)if(!in[i]&&same(i,hit)){in[i]=1;left--;}}}
 for(int c:vs)vself[c]=0;e.fail=!ok;return ok;}
static long conflicts(int n,bool bump){Net&e=N[n];long s=0;mark(n,-1);for(auto&g:e.seg){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);int q=max(1,(int)ceil(L/G));for(int i=0;i<=q;i++){int c=id((int)lround((g.a.first+(g.b.first-g.a.first)*i/q)/G),(int)lround((g.a.second+(g.b.second-g.a.second)*i/q)/G));if(use_[e.k*NL+g.l][c]){s++;if(bump&&hist[g.l][c]<400)hist[g.l][c]+=3;}}}
 for(auto&v:e.via){int c=id((int)lround(v.p.first/G),(int)lround(v.p.second/G));if(vuse[vk(n)][c]){s++;if(bump&&viah[c]<250)viah[c]+=2;}}mark(n,1);return s;}
static bool legal(int n){Net&e=N[n];for(auto&g:e.seg)if(!freeseg(n,g.l,g.a,g.b,false))return false;return true;}
int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");int nk,nn,np,nz;double W,H;int iters=atoi(argv[3]);USEFS=argc>6;double tmax=atof(argv[4]);if(fscanf(f,"%lf %lf %d %d %d %d",&W,&H,&nk,&nn,&np,&nz)!=6)return 1;NX=(int)lround(W/G)+1;NY=(int)lround(H/G)+1;size_t C=(size_t)NX*NY;
 K.resize(nk);for(auto&k:K)if(fscanf(f,"%lf %lf",&k.h,&k.c)!=2)return 1;N.resize(nn);char b[128];for(auto&n:N){if(fscanf(f,"%127s %d %d %d %d",b,&n.k,&n.mask,&n.plane,&n.prio)!=5)return 2;n.name=b;}
 P.resize(np);for(int i=0;i<np;i++){Pad&p=P[i];int m;if(fscanf(f,"%d %d %lf %lf %lf %d %d",&p.net,&p.mask,&p.cx,&p.cy,&p.drill,&p.hole,&m)!=7)return 3;for(int j=0;j<m;j++){double x,y;if(fscanf(f,"%lf %lf",&x,&y)!=2)return 3;p.poly.push_back({x,y});}if(p.net>=0&&!p.hole)N[p.net].pads.push_back(i);}
 Z.resize(nz);for(auto&z:Z){int m;if(fscanf(f,"%d %d %d %d",&z.kind,&z.net,&z.mask,&m)!=4)return 4;for(int j=0;j<m;j++){double x,y;if(fscanf(f,"%lf %lf",&x,&y)!=2)return 4;z.p.push_back({x,y});}}
 hard.assign(nk*NL,vector<int16_t>(C,0));use_.assign(nk*NL,vector<uint8_t>(C,0));for(int g=0;g<4;g++){vhard[g].assign(C,0);vuse[g].assign(C,0);}viah.assign(C,0);plane.assign(C,0);plane2.assign(C,0);gapm.assign(C,0);own2.assign(C,0);spalt.assign(C,0);for(int l=0;l<NL;l++)hist[l].assign(C,0);
 for(auto&p:P){if(p.hole){vector<Pt> h={{p.cx-1e-4,p.cy},{p.cx,p.cy+1e-4},{p.cx+1e-4,p.cy}};for(int k=0;k<nk;k++)rseg({p.cx,p.cy},{p.cx,p.cy},p.drill/2+0.25+K[k].h+EPS,[&](int c){for(int l=0;l<NL;l++)hard[k*NL+l][c]=-1;});rseg({p.cx,p.cy},{p.cx,p.cy},p.drill/2+0.25+VR+EPS,[&](int c){for(int g=0;g<4;g++)vhard[g][c]=-1;});}else{addhard(p.net,p.mask,p.poly);if(p.drill>0)rseg({p.cx,p.cy},{p.cx,p.cy},p.drill/2+VD+HH+EPS,[&](int c){for(int g=0;g<4;g++)vhard[g][c]=-1;});}}
 // Zonen: kind 0 = reservierte Flaeche eines Netzes, 1 = Sperrflaeche Leiterbahn+Via, 2 = Ebene auf In1 (plane), 3 = Via-Sperre
 for(auto&z:Z){if(z.kind==0){ // reservierte Leistungsflaeche; um fremde Pads bleibt ein Hof von 1,3 mm fuer deren Anschluss frei
   vector<Pt> f;for(auto&p:P)if(p.net!=z.net&&(p.mask&z.mask)&&polyd(p.cx,p.cy,z.p)<2)f.push_back({p.cx,p.cy});auto near=[&](int c){for(auto&q:f)if(hypot(q.first-(c%NX)*G,q.second-(c/NX)*G)<1.3)return true;return false;};
   for(int k=0;k<nk;k++)rpoly(z.p,K[k].h+max(cl(z.net,K[k].c),0.0)+EPS,[&](int c){if(near(c))return;for(int l=0;l<NL;l++)if(z.mask>>l&1)own(hard[k*NL+l][c],z.net);});for(int g=0;g<4;g++)rpoly(z.p,VR+cl(z.net,VC[g])+EPS,[&](int q){if(!near(q))own(vhard[g][q],z.net);});}else if(z.kind==1){for(int k=0;k<nk;k++)rpoly(z.p,K[k].h+EPS,[&](int c){for(int l=0;l<NL;l++)if(z.mask>>l&1)hard[k*NL+l][c]=-1;});}else if(z.kind==7)rpoly(z.p,1e-3,[&](int c){spalt[c]=1;});else if(z.kind==5)rpoly(z.p,1e-3,[&](int c){own2[c]=(int16_t)(z.net+1);});else if(z.kind==6){for(int k=0;k<nk;k++)rpoly(z.p,K[k].h+EPS,[&](int c){for(int l=0;l<NL;l++)if(z.mask>>l&1)own(hard[k*NL+l][c],z.net);});}else if(z.kind==4){rpoly(z.p,1e-3,[&](int c){gapm[c]=1;});for(auto&p:P)if(p.net>=0&&polyd(p.cx,p.cy,z.p)==0)N[p.net].isl=true;}else if(z.kind==2)rpoly(z.p,1e-3,[&](int c){(z.mask==2?plane2:plane)[c]=(int16_t)(z.net+1);});else rpoly(z.p,VR+EPS,[&](int c){for(int g=0;g<4;g++)vhard[g][c]=-1;});}
 for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){double d=min(min(x*G,y*G),min(W-x*G,H-y*G));double cx=min(x*G,W-x*G),cy=min(y*G,H-y*G);if(cx<3&&cy<3)d=min(d,3-hypot(3-cx,3-cy));int c=id(x,y);for(int k=0;k<nk;k++)if(d<0.5+K[k].h)for(int l=0;l<NL;l++)hard[k*NL+l][c]=-1;if(d<0.5+VR)for(int g=0;g<4;g++)vhard[g][c]=-1;}
 // vorgegebene (feste) Leiterbahnen: Zeilen "S netz lage h x0 y0 x1 y1" / "V netz x y"
 int nf;if(fscanf(f,"%d",&nf)==1)for(int i=0;i<nf;i++){char t;int n;if(fscanf(f," %c %d",&t,&n)!=2)return 5;if(t=='S'){int l;double h,a,bb,c,d;if(fscanf(f,"%d %lf %lf %lf %lf %lf",&l,&h,&a,&bb,&c,&d)!=6)return 5;N[n].fs.push_back({{a,bb},{c,d},l,h});for(int k=0;k<nk;k++)rseg({a,bb},{c,d},h+K[k].h+max(K[N[n].k].c,K[k].c)+EPS,[&](int q){own(hard[k*NL+l][q],n);});for(int g=0;g<4;g++)rseg({a,bb},{c,d},h+VR+max(K[N[n].k].c,VC[g])+EPS,[&](int q){own(vhard[g][q],n);});}
   else{double x,y,vr,vd;if(fscanf(f,"%lf %lf %lf %lf",&x,&y,&vr,&vd)!=4)return 5;N[n].fv.push_back({{x,y},vr,vd});for(int k=0;k<nk;k++)for(int l=0;l<NL;l++)rseg({x,y},{x,y},vr+K[k].h+max(K[N[n].k].c,K[k].c)+EPS,[&](int q){own(hard[k*NL+l][q],n);});rseg({x,y},{x,y},max(vr+VR+max(K[N[n].k].c,0.25),vd+VD+HH)+EPS,[&](int q){for(int g=0;g<4;g++)vhard[g][q]=-1;});}}
 fclose(f);vector<int> ord;for(int i=0;i<nn;i++)if(N[i].k>=0&&(N[i].plane>0?!N[i].pads.empty():N[i].pads.size()>1)&&N[i].prio>=0)ord.push_back(i);auto len=[&](int n){double x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(int i:N[n].pads){x0=min(x0,P[i].cx);x1=max(x1,P[i].cx);y0=min(y0,P[i].cy);y1=max(y1,P[i].cy);}return x1-x0+y1-y0;};
 sort(ord.begin(),ord.end(),[&](int a,int b){if(N[a].prio!=N[b].prio)return N[a].prio<N[b].prio;return len(a)<len(b);});
 auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int NT=argc>5?atoi(argv[5]):6;vector<Ctx> ctx(NT);for(auto&c:ctx){c.bq=new Bucket();c.vself.assign(C,0);c.nd.assign(C*NL,Nd());c.tgt.assign(C*NL,0);}
 vector<array<double,4>> bx(nn);for(int n:ord){auto&q=bx[n];q={1e9,1e9,-1e9,-1e9};for(int i:N[n].pads){q[0]=min(q[0],P[i].cx-3);q[1]=min(q[1],P[i].cy-3);q[2]=max(q[2],P[i].cx+3);q[3]=max(q[3],P[i].cy+3);}}
 for(int it=0;it<iters;it++){PRES=it==0?0.6:min(40.0,0.8*pow(1.35,it));long bad=0;int rr=0,fl=0;// Netze einer Runde in Stapeln zu NT: Jeder Faden sieht denselben Stand, Kollisionen loest die naechste Runde
  vector<int> todo=ord;for(size_t p=0;!todo.empty();){vector<int> b;(void)p;vector<int> rest;for(int n:todo){if((int)b.size()>=NT){rest.push_back(n);continue;}bool ov=false;for(int m:b)ov=ov||(bx[n][0]<bx[m][2]&&bx[m][0]<bx[n][2]&&bx[n][1]<bx[m][3]&&bx[m][1]<bx[n][3]);if(ov){rest.push_back(n);continue;}if(it>0&&!N[n].fail&&conflicts(n,false)==0)continue;b.push_back(n);}todo.swap(rest);if(b.empty()){if(todo.empty())break;continue;}rr+=b.size();if(it>0)for(int n:b)mark(n,-1);
   {vector<thread> T;atomic<size_t> nx{0};int w=min<int>(NT,b.size());for(int k=0;k<w;k++)T.emplace_back([&,k]{X=&ctx[k];size_t i;while((i=nx++)<b.size())routenet(b[i],30);});for(auto&x:T)x.join();}for(int n:b)mark(n,1);if(el()>tmax)break;}
  int nb=0;string who;for(int n:ord){long c=conflicts(n,true);if(c){bad+=c;nb++;if(who.size()<160)who+=N[n].name+" ";}if(N[n].fail)fl++;}printf("Runde %d: neu %d, Konfliktnetze %d (%ld Zellen), offen %d, %.0f s  %s\n",it,rr,nb,bad,fl,el(),nb<12?who.c_str():"");fflush(stdout);if(nb==0&&(fl==0||it>25))break;{static long bst=1e9;static int still=0;if(bad<bst){bst=bad;still=0;}else if(++still>=6&&fl==0)break;}if(el()>tmax)break;}
 f=fopen(argv[2],"w");double tot=0;int nv=0;for(int n:ord){long c=conflicts(n,false);fprintf(f,"N %s %d %ld\n",N[n].name.c_str(),(int)N[n].fail,c);for(auto&g:N[n].seg){fprintf(f,"S %d %.4f %.4f %.4f %.4f %.4f\n",g.l,2*g.h,g.a.first,g.a.second,g.b.first,g.b.second);tot+=hypot(g.a.first-g.b.first,g.a.second-g.b.second);}for(auto&v:N[n].via){fprintf(f,"V %.4f %.4f\n",v.p.first,v.p.second);nv++;}if(N[n].fail)printf("offen: %s\n",N[n].name.c_str());if(c){mark(n,-1);int q=0;for(auto&g:N[n].seg){double L=hypot(g.b.first-g.a.first,g.b.second-g.a.second);int m=max(1,(int)ceil(L/G));for(int i=0;i<=m&&q<3;i++){double x=g.a.first+(g.b.first-g.a.first)*i/m,y=g.a.second+(g.b.second-g.a.second)*i/m;if(use_[N[n].k*NL+g.l][id((int)lround(x/G),(int)lround(y/G))]){printf("  Konflikt %s Lage %d bei %.2f %.2f\n",N[n].name.c_str(),g.l,x,y);q++;break;}}}for(auto&v:N[n].via)if(vuse[vk(n)][id((int)lround(v.p.first/G),(int)lround(v.p.second/G))]&&q++<5)printf("  Konflikt %s Via bei %.2f %.2f\n",N[n].name.c_str(),v.p.first,v.p.second);mark(n,1);}}
 fclose(f);printf("Leitung %.0f mm, %d Vias, %ld Knoten, %.0f s\n",tot,nv,expd.load(),el());(void)legal;return 0;}
