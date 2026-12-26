#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <thread>
#include <vector>
#include <atomic>
using namespace std;
struct V{
 float x,y,z;
 float& operator[](int i){return (&x)[i];}
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float k)const{return {x*k,y*k,z*k};}
 V operator*(V k)const{return {x*k.x,y*k.y,z*k.z};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 float norm()const{return sqrtf(dot(*this));}
 V unit()const{return *this*(1.f/norm());}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
};
V inv(V x){for(int i=0;i<3;i++)x[i]=fabsf(x[i])<1e-6f?1e6f:1.f/x[i];return x;}
struct Piece {V a,b,col;int tex;};
struct Grid {int n=0; vector<Piece> b;};
Grid field[112][112][112];
struct Hit {float t;int k;Piece* mat;};
bool box(V o,V r,V a,V b,float& t,int& k){
 float near=-1e4f,far=1e4f;
 for(int i=0;i<3;i++){
  float u=(a[i]-o[i])*r[i],v=(b[i]-o[i])*r[i];
  if(u>v)swap(u,v);if(u>near){k=i;near=u;}far=min(far,v);
 }
 t=near;return near<far && far>0;
}
Hit trace(V o,V d,float cap=500,bool sh=false){
 V id=inv(d);float t;int k=0;
 if(!box(o,id,{0,0,0},{112,112,112},t,k)||t>cap)return{cap,0,nullptr};
 t=max(t,0.f);V p=o+d*(t+.0002f),next,dt;
 int cell[3],dir[3];
 for(int i=0;i<3;i++){
  cell[i]=int(floorf(p[i]));dir[i]=id[i]>0?1:-1;dt[i]=fabs(id[i]);
  next[i]=(cell[i]+(dir[i]>0)-o[i])*id[i];
 }
 while(unsigned(cell[0])<112&&unsigned(cell[1])<112&&unsigned(cell[2])<112&&t<cap){
  Grid& g=field[cell[0]][cell[1]][cell[2]];
  if(g.n){
   Hit h={cap,0,nullptr};
   for(int j=0;j<g.n;j++){
    Piece& m=g.b[j];if(sh&&(m.tex==5||m.tex==6))continue;
    float cand;int kk=0;
    if(box(o,id,m.a,m.b,cand,kk)&&cand>=0&&cand<h.t)h={cand,kk,&m};
   }
   if(h.mat)return h;
  }
  int j=next.x<next.y?0:1;if(next.z<next[j])j=2;
  t=next[j];cell[j]+=dir[j];next[j]+=dt[j];
 }
 return{cap,0,nullptr};
}
float frac(float v){return v-floorf(v);}
float noise(int a,int b,int c){
 unsigned h=unsigned(a)*72733u+unsigned(b)*518939u+unsigned(c)*9482011u;
 h=(h^(h>>16))*0x7feb352du;h=(h^(h>>15))*0x846ca68bu;return float(h&65535u)/65536.f;
}
thread_local unsigned sr=17;
float rnd(){sr=sr*1664525u+1013904223u;return (sr>>8)*(1.f/16777216.f);}
V jitter(){return {rnd()-.5f,rnd()-.5f,rnd()-.5f};}
V sun=V{.59,1,.48}.unit();
int interior=0;
V color(V o,V d){
 Hit h=trace(o,d);
 if(!h.mat)return {246,244,238};
 V at=o+d*h.t,n={0,0,0};n[h.k]=d[h.k]>0?-1:1;
 V p=at+n*.003f;
 auto& b=*h.mat;
 V col=b.col;
 float u=h.k==0?at.z:at.x,v=h.k==1?at.z:at.y;
 float s=frac(u),t=frac(v);
 float edge=min(min(s,t),min(1.f-s,1.f-t));
 float a=noise(floorf(u*16),floorf(v*16),int(7*at[h.k]));
 float q=noise(int(floorf(u)),int(floorf(v)),int(7*at[h.k]));
 float f=.947f+.07f*a+.049f*q;
 if(b.tex==1||b.tex==2||b.tex==4){
  float j=b.tex==1?2:3;
  float x=u*(b.tex==4?.5f:j*.72f)+floorf(v*j)*.5f,y=v*j;
  f*=.92f+noise(floorf(x),floorf(y),int(2*at[h.k]))*.145f;
  if(frac(x)<.042f||frac(y)<.075f)f*=.69f;
  else if(frac(y)<.15f)f*=1.13f;
 }else if(b.tex==3){
  f*=.83f+.29f*noise(int(u*13),int(v*1.6f),int(7*at[h.k]));
 }else if(b.tex==8){
  float r=max(fabsf(s-.5f),fabsf(t-.5f));if((r>.14&&r<.28)||r>.41)f*=.64;
 }else if(b.tex==5){
  return col*(edge<.078f?.51f:1.04f+.13f*a)+V{4,5,7};
 }else if(b.tex==6)return {255,216,119};
 if(edge<.021f)f*=.88f;
 if(edge>.021f&&edge<.052f)f*=1.075;
 float ao=0;
 for(int i=0;i<3;i++){
  V ray=(jitter().unit()+n*1.015f).unit();
  auto a=trace(p,ray,3.8f,true);
  ao+=min(1.f,a.t/3.8f);
 }
 ao=ao/3;
 float key=max(0.f,n.dot(sun));
 if(key>0 && trace(p,(sun+jitter()*.18f).unit(),120,true).mat)key*=.095f;
 float light=(.52f+.28f*ao+.08f*n.y)+key*.40f;
 if(interior)light=.58f+.29f*ao+.18f*key+.065f*n.y;
 float shade=.74f+.26f*ao;
 V out=col*(light*f*shade);
 out=out+V{12,9,7}*(1.f-ao);
 if(interior)out=out*V{1.13f,1.04f,.93f};
 return out;
}
int main(int argc,char**argv){
 if(argc!=12)return 2;
 FILE*in=fopen(argv[1],"r");if(!in)return 3;
 int x,y,z,k;unsigned hex; V a,b;
 while(fscanf(in,"%d%d%d%f%f%f%f%f%f%x%d",&x,&y,&z,&a.x,&a.y,&a.z,&b.x,&b.y,&b.z,&hex,&k)==11){
  V o={(float)x,(float)y,(float)z};
  if (unsigned(x)>=112 || unsigned(y)>=112 || unsigned(z)>=112) return 4;
  Grid&g=field[x][y][z]; g.b.emplace_back();
  g.b[g.n++]={a+o,b+o,{float(hex>>16),float((hex>>8)&255),float(hex&255)},k};
 }
 fclose(in);
 int w=atoi(argv[3]),hh=atoi(argv[4]),ss=atoi(argv[8]);
 float az=atof(argv[5])*.01745329252f,el=atof(argv[6])*.01745329252f,unit=atof(argv[7]);
 V v={cosf(el)*sinf(az),sinf(el),cosf(az)*cosf(el)},rt={cosf(az),0,-sinf(az)},up=v.cross(rt);
 V c={float(atof(argv[9])),float(atof(argv[10])),float(atof(argv[11]))};
 if (w<1 || hh<1 || w>4096 || hh>4096 || ss<1 || ss>4 || !unit) return 5;
 bool pers=unit<0;
 interior=pers;
 vector<unsigned char> img(w*hh*3);
 atomic<int> row=0;
 auto worker=[&](){
  for(;;){
   int j=row.fetch_add(1);if(j>=hh)return;
   sr=j+562;
   for(int i=0;i<w;i++){
    V tot={0,0,0};
    for(int py=0;py<ss;py++)for(int px=0;px<ss;px++){
     V offset=rt*(i+(px+.5f)/ss-w*.5f)+up*(hh*.5f-j-(py+.5f)/ss);
     V o=pers?c:c+v*208.f+offset*(1.f/unit);
     V d=pers?(offset*(1.f/(-unit))-v).unit():v*-1.f;
     tot=tot+color(o,d);
    }
    for(int q=0;q<3;q++)img[(j*w+i)*3+q]=(unsigned char)clamp(tot[q]/(ss*ss),0.f,255.f);
   }
  }
 };
 thread team[6];for(auto& t:team)t=thread(worker);for(auto&t:team)t.join();
 FILE*out=fopen(argv[2],"wb");if(!out)return 6;fprintf(out,"P6\n%d %d\n255\n",w,hh);
 fwrite(img.data(),1,img.size(),out);fclose(out);
}
