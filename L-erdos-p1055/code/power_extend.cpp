// Read surviving 172-letter windows (one per line). Every length >=172
// has three-periodic exponents from position 7 to the penultimate position.
#include <string>
#include <iostream>
#include <set>
#include <algorithm>
int main(){
    std::set<std::string> prefixes,windows;
    std::string w;
    while(std::getline(std::cin,w)) {
        if(w.empty()||w[0]=='#')continue;
        if(w.size()!=172||w.find_first_not_of("37")!=std::string::npos)return 1;
        windows.insert(w);
        for(int i=7;i<=168;++i)
            if(std::count(w.begin()+i,w.begin()+i+3,'7')!=1)return 2;
        prefixes.insert(w.substr(0,10));
    }
    if(windows.size()!=30 || prefixes.size()!=15)return 4;
    const int cap=13136;
    std::cout<<"windows="<<windows.size()<<" starts="<<prefixes.size()<<"\n";
    int best=0;
    for(auto prefix:prefixes) {
        w=prefix;while(w.size()<cap)w.push_back(w[w.size()-3]);
        int bound=cap,reason=0;
        for(int p=3;p<=bound+1;p+=2){
            bool prime=true;
            for(int d=3;d*d<=p;d+=2)if(p%d==0)prime=false;
            if(!prime)continue;
            bool used[cap+2]={};
            int left=p-1,c=0,d=1;
            used[0]=true;
            for(int i=0;i<bound;++i){
                c=(c+d)%p;d=(d<<int(w[i]-'0'))%p;
                if(!used[c]) {
                    used[c]=true;
                    if(--left==0) {bound=i;reason=p;break;}
                }
            }
        }
        best=std::max(best,bound);
        std::cout<<prefix<<" limit "<<bound<<" prime "<<reason<<"\n";
    }
    std::cout<<"maximum="<<best<<"\n";
    if(best>=cap||best<172)return 3;
}
