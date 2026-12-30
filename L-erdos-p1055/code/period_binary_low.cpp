// Independent low-bit enumeration. The binary value read from the right
// is -c/E in Z_2. At the end of each token the new numerator is in [1,E).
#include <cstdint>
#include <cstdio>
using U = std::uint64_t;
constexpr U E = 47143970055ULL;
U leaves, pairs, survivors, longest, witness;
void walk(U c, U bits) {
    // The string read so far specifies c mod 2^bits. Track c directly.
    if (bits>=36) {
        c &= (1ULL<<bits)-1;
        ++leaves;
        if (!c || c>=E || c%(1093*3511)==0) return;
        ++pairs;
        U r=c,j=0;
        while (j<128) {
            if (r%2==1) {r=(r+E)/2; ++j;}
            else if (r%4==0) {r/=4; j+=2;}
            else break;
        }
        if (j>longest) {longest=j; witness=c;}
        if (j>=128) ++survivors;
        return;
    }
    // A residue c mod 2^bits alone does not determine the high bits
    // of -E times the prefix. Keep the product modulo 2^37 until the leaf.
    // Unsigned arithmetic modulo 2^64 preserves the required low 37 bits.
    walk(c,bits+2);
    walk((c-(E<<bits))&((1ULL<<37)-1),bits+1);
}
int main() {
    walk(0,0);
    std::printf("leaves=%llu candidates=%llu survivors=%llu longest=%llu witness=%llu\n",
       (unsigned long long)leaves,(unsigned long long)pairs,(unsigned long long)survivors,
       (unsigned long long)longest,(unsigned long long)witness);
    return survivors ? 1 : 0;
}
