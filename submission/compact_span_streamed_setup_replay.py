from random import Random

import replay as old
from compact_combinadic_replay import new_encoder
from compact_exact_state_replay import code
from compact_streamed_setup_replay import check_formats, check_word_streams, streamed


def ranked_layouts():
    rng = Random(140501)
    fields = moves = state_bits = 0
    for q,b,d,t in ((9,5,3,3),(11,6,4,4),(13,7,5,5),(14,6,5,7)):
        _,_,_,_,F = code(q,d,False)
        low = b+t
        stripe_mask = (1<<low)-1
        raw = [rng.getrandbits(b) for _ in range(1<<q)]
        source = [v if j&stripe_mask else 0 for j,v in enumerate(raw)]
        Q = (1<<b)+1
        serial,butterflies,transfers = streamed(source,Q)
        reference = old.walsh(source,Q)
        assert serial==reference and transfers==6*butterflies
        prior = new_encoder(reference,b,low,F)[0]
        revised = new_encoder(serial,b,low,F)[0]
        assert prior==revised
        fields += len(source)
        moves += transfers
        state_bits += len(revised)
    return fields,moves,state_bits


if __name__=='__main__':
    print('compact streamed setup words, butterflies and transfers',*check_word_streams())
    print('compact streamed setup identical layouts, words and state bits',*check_formats())
    print('span streamed ranked setup fields, moves and exact state bits',*ranked_layouts())
