// Exact finite test for purely periodic base-two expansions with even zero runs.
// The reduced denominator must contain at least one of the exceptional primes.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using U = std::uint64_t;
constexpr U E = 1093ULL*3511*27*5*7*13;
static_assert(E == 47143970055ULL && E < (1ULL<<36));
U nodes, candidates, tested, survivors, longest, witness;

// Parse only at token boundaries. Allowed tokens are 1 and 00.
// At depth b with accepted prefix h, the residual numerator is
// c*2^b-h*E. Within this cylinder residuals are an arithmetic
// progression with stride 2^b. Enumerate without forming c*2^b.
void walk(U first, U stride, U c, U bits) {
    ++nodes;
    if (first >= E) std::abort();
    if (stride >= E) {
        ++candidates;
        if (c%(1093*3511)==0) return; // reduced denominator has neither prime
        ++tested;
        U r=first, j=bits;
        while (j<128) {
            if (r >= (E+1)/2) {r = 2*r-E; ++j;}
            else if (4*r<E) {r=4*r; j+=2;}
            else break;
        }
        if (j>longest) {longest=j; witness=c;}
        if (j>=128) {++survivors; if (survivors<=10) std::printf("survivor %llu\n", (unsigned long long)c);}
        return;
    }
    if (4*first<E) walk(4*first,4*stride,c,bits+2);
    U cut=(E+1)/2;
    U skip= first>=cut ? 0 : (cut-first+stride-1)/stride;
    U next=first+stride*skip;
    if (next<E) walk(2*next-E,2*stride,c+skip,bits+1);
}

int main() {
    // All c=1,...,E-1. Zero is excluded.
    walk(1,1,1,0);
    std::printf("nodes=%llu candidates=%llu tested=%llu survivors=%llu longest=%llu witness=%llu\n",
       (unsigned long long)nodes,(unsigned long long)candidates,(unsigned long long)tested,(unsigned long long)survivors,
       (unsigned long long)longest,(unsigned long long)witness);
    return survivors ? 1 : 0;
}
