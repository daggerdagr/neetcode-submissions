class Solution:

    def encode(self, strs: List[str]) -> str:

        """
        split string using "splitter char", e.g. ;
        for actually capturing ";", escape it, e.g. |;

        in: "a|;b"
        | -> ||
        ; -> |;
        enc: "a|||;b"
        || -> ||
        |; -> ;
        (double || so decoder can always assume that
        if we encounter a |, check the next character -
        should be either | or ;, error if neither)
        dec: "a|;b"
        """
        final = []
        for s in strs:
            for c in s:
                if c == "|":
                    c = "||"
                elif c == ";":
                    c = "|;"
                final.append(c)
            final.append(";")

        results = ''.join(final)
        return results
        


    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        str_sofar = []
        i = 0
        while i < len(s):
            # TODO: write the spacer decoding
            c = s[i]
            if c == "|":
                next_i = i + 1
                if next_i >= len(s):
                    pass
                next_c = s[next_i]
                if next_c == "|" or next_c == ";":
                    c = next_c
                    i = next_i
            elif c == ";":
                decoded_strs.append(''.join(str_sofar))
                str_sofar = []
                c = ''
            
            if c:
                str_sofar.append(c)
            i += 1

        return decoded_strs

