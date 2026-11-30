#include <algorithm>
#include <array>
#include <cmath>
#include <queue>
#include <utility>
#include <vector>
extern "C" void paths(int w,int h,double step,const unsigned char* metal,const unsigned char* clear,const unsigned char* vias,const unsigned char* validvia,int source,double material,double viafee,int* pred,float* d){
 int plane=w*h,N=4*plane;std::fill_n(pred,N,-1);std::fill_n(d,N,1e30f); d[source]=0;
 std::priority_queue<std::pair<float,int>> q;q.push({0,source});
 const std::array<int,8> dx={-1,1,0,0,-1,1,-1,1},dy={0,0,-1,1,-1,-1,1,1};
 const double depth[4]={0,.22,1.32,1.6};
 while(!q.empty()){auto [m,n]=q.top();q.pop();if(-m>d[n])continue;
   int l=n/plane,pos=n%plane,x=pos%w,y=pos/w;
   auto relax=[&](int b,float cost){float v=d[n]+cost;if(v+.0000001<d[b]){d[b]=v;pred[b]=n;q.push({-v,b});}};
   for(int j=0;j<8;++j){int xx=x+dx[j],yy=y+dy[j];if(xx<1||yy<1||xx>=w-1||yy>=h-1)continue;
    int b=n+dy[j]*w+dx[j]; bool old=metal[n]&&metal[b];bool fresh=clear[n]&&clear[b];
    if(!old&&!fresh)continue;
    if(j>=4){int y1=n+dy[j]*w,x1=n+dx[j];if(old && !metal[y1] && !metal[x1])old=false;if(fresh && (!clear[y1] || !clear[x1]))fresh=false;if(!old&&!fresh)continue;}
    relax(b,step*(j<4?1.:1.41421356237)*(old?1.:material*(l==1?1.35:1.)));
   }
   if(vias[pos]||validvia[pos])for(int k=0;k<4;k++)if(k!=l){
    int b=k*plane+pos;bool existing=vias[pos]&&metal[n]&&metal[b];bool create=validvia[pos]&&clear[n]&&clear[b];
    if(existing||create)relax(b,std::abs(depth[l]-depth[k])+(existing?0.:viafee));
   }
 }
}
