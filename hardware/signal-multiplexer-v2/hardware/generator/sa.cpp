// Simulated Annealing fuer die Platzierung einer Funktionsgruppe. Eingabe: Textdatei von place.py, Ausgabe: Posen.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <ctime>
#include <string>
#include <algorithm>
#include <random>
using namespace std;
struct Pad{double x,y;int net;};
struct Part{string ref;bool fix;double x,y;int r;double m;vector<array<double,4>> box;vector<Pad> pads;vector<int> rots;vector<int> nets,pairs;double reg[4];};
struct Net{double w;vector<pair<int,int>> pins;bool ex=0,ey=0;double tx=0,ty=0;double tw=0;};
struct Pair{int a,pa,b,pb;double w,d0;};
static vector<Part> P;static vector<Net> N;static vector<Pair> Q;
static inline void rot(int r,double x,double y,double&X,double&Y){switch(r){case 0:X=x;Y=y;break;case 1:X=y;Y=-x;break;case 2:X=-x;Y=-y;break;default:X=-y;Y=x;}}
static inline void padpos(int p,int k,double&X,double&Y){double a,b;rot(P[p].r,P[p].pads[k].x,P[p].pads[k].y,a,b);X=P[p].x+a;Y=P[p].y+b;}
static inline void boxat(const Part&p,int k,double*o){double a,b,c,d;rot(p.r,p.box[k][0],p.box[k][1],a,b);rot(p.r,p.box[k][2],p.box[k][3],c,d);o[0]=min(a,c)+p.x-p.m;o[1]=min(b,d)+p.y-p.m;o[2]=max(a,c)+p.x+p.m;o[3]=max(b,d)+p.y+p.m;}
static double netc(int n){Net&e=N[n];double x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,X,Y;for(auto&q:e.pins){padpos(q.first,q.second,X,Y);x0=min(x0,X);x1=max(x1,X);y0=min(y0,Y);y1=max(y1,Y);}
 double c=e.pins.size()>1?(x1-x0+y1-y0)*e.w:0;if(e.ex)c+=e.tw*max(0.0,max(x0-e.tx,e.tx-x1));if(e.ey)c+=e.tw*max(0.0,max(y0-e.ty,e.ty-y1));return c;}
static double pairc(int i){Pair&q=Q[i];double a,b,c,d;padpos(q.a,q.pa,a,b);padpos(q.b,q.pb,c,d);return q.w*max(0.0,fabs(a-c)+fabs(b-d)-q.d0);}
static double ovl(int i,int j){if(i==j)return 0;double s=0;double A[4],B[4];for(size_t a=0;a<P[i].box.size();a++){boxat(P[i],a,A);for(size_t b=0;b<P[j].box.size();b++){boxat(P[j],b,B);double w=min(A[2],B[2])-max(A[0],B[0]),h=min(A[3],B[3])-max(A[1],B[1]);if(w>0&&h>0)s+=min(w,h)*2+w*h*0.3;}}return s;}
static double regc(int i){Part&p=P[i];double s=0,A[4];for(size_t a=0;a<p.box.size();a++){boxat(p,a,A);s+=max(0.0,p.reg[0]-A[0])+max(0.0,p.reg[1]-A[1])+max(0.0,A[2]-p.reg[2])+max(0.0,A[3]-p.reg[3]);}return s;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");double secs=atof(v[3]);unsigned seed=atoi(v[4]);int np,nn,nq;if(fscanf(f,"%d %d %d",&np,&nn,&nq)!=3)return 1;P.resize(np);N.resize(nn);Q.resize(nq);
 for(auto&p:P){char b[64];int fx,nb,npd,nr;if(fscanf(f,"%63s %d %lf %lf %d %lf %d %d %d %lf %lf %lf %lf",b,&fx,&p.x,&p.y,&p.r,&p.m,&nb,&npd,&nr,&p.reg[0],&p.reg[1],&p.reg[2],&p.reg[3])!=13)return 2;p.ref=b;p.fix=fx;
  for(int i=0;i<nb;i++){array<double,4>q;if(fscanf(f,"%lf %lf %lf %lf",&q[0],&q[1],&q[2],&q[3])!=4)return 3;p.box.push_back(q);}
  for(int i=0;i<npd;i++){Pad q;if(fscanf(f,"%lf %lf %d",&q.x,&q.y,&q.net)!=3)return 4;p.pads.push_back(q);}
  for(int i=0;i<nr;i++){int q;if(fscanf(f,"%d",&q)!=1)return 5;p.rots.push_back(q);}}
 for(auto&n:N){int ex,ey;if(fscanf(f,"%lf %d %lf %d %lf %lf",&n.w,&ex,&n.tx,&ey,&n.ty,&n.tw)!=6)return 6;n.ex=ex;n.ey=ey;}
 for(auto&q:Q)if(fscanf(f,"%d %d %d %d %lf %lf",&q.a,&q.pa,&q.b,&q.pb,&q.w,&q.d0)!=6)return 7;fclose(f);
 for(int i=0;i<np;i++){for(int k=0;k<(int)P[i].pads.size();k++){int n=P[i].pads[k].net;if(n>=0){N[n].pins.push_back({i,k});if(P[i].nets.empty()||find(P[i].nets.begin(),P[i].nets.end(),n)==P[i].nets.end())P[i].nets.push_back(n);}}}
 for(int i=0;i<nq;i++){P[Q[i].a].pairs.push_back(i);if(Q[i].b!=Q[i].a)P[Q[i].b].pairs.push_back(i);}
 vector<int> mv;for(int i=0;i<np;i++)if(!P[i].fix)mv.push_back(i);mt19937 g(seed);uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);
 double lam=2;auto local=[&](int i){double s=0;for(int n:P[i].nets)s+=netc(n);for(int q:P[i].pairs)s+=pairc(q);double o=0;for(int j=0;j<np;j++)o+=ovl(i,j);return s+lam*o+lam*3*regc(i);};
 auto total=[&](double&w,double&o){w=0;o=0;for(int n=0;n<nn;n++)w+=netc(n);for(int q=0;q<nq;q++)w+=pairc(q);for(int i=0;i<np;i++){o+=3*regc(i);for(int j=i+1;j<np;j++)o+=ovl(i,j);}};
 double T0=atof(v[5]),span=atof(v[6]);long it=0;clock_t t0=clock();double fr=0;vector<array<double,3>>best(np);double bc=1e18;
 while(true){if(it%2000==0){fr=double(clock()-t0)/CLOCKS_PER_SEC/secs;if(fr>=1)break;lam=2+60*fr*fr;if(fr>0.9){double w,o;total(w,o);double k=w+500*o;if(k<bc){bc=k;for(int i=0;i<np;i++)best[i]={P[i].x,P[i].y,(double)P[i].r};}}}it++;
  double T=T0*pow(0.002,fr),s=max(0.15,span*pow(0.01,fr));int i=mv[g()%mv.size()];
  if(U(g)<0.12&&mv.size()>1){int j=mv[g()%mv.size()];if(j==i)continue;double b=local(i)+local(j);swap(P[i].x,P[j].x);swap(P[i].y,P[j].y);double a=local(i)+local(j);if(a>b&&U(g)>=exp((b-a)/T)){swap(P[i].x,P[j].x);swap(P[i].y,P[j].y);}continue;}
  double b=local(i),ox=P[i].x,oy=P[i].y;int orr=P[i].r;if(U(g)<0.2&&P[i].rots.size()>1)P[i].r=P[i].rots[g()%P[i].rots.size()];else{P[i].x=round((P[i].x+G(g)*s)*20)/20;P[i].y=round((P[i].y+G(g)*s)*20)/20;}
  double a=local(i);if(a>b&&U(g)>=exp((b-a)/T)){P[i].x=ox;P[i].y=oy;P[i].r=orr;}}
 for(int i=0;i<np;i++){P[i].x=best[i][0];P[i].y=best[i][1];P[i].r=(int)best[i][2];}double w,o;total(w,o);f=fopen(v[2],"w");fprintf(f,"%.2f %.3f %ld\n",w,o,it);for(auto&p:P)fprintf(f,"%s %.3f %.3f %d\n",p.ref.c_str(),p.x,p.y,p.r*90);fclose(f);printf("%s draht %.1f ueberlapp %.3f it %ld\n",v[2],w,o,it);}
