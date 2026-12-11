import numpy as np
import pmt
from gnuradio import gr

class blk(gr.sync_block):
    def __init__(self, len_tag_key="packet_len"):
        gr.sync_block.__init__(
            self,
            name="Add TX EOB Tag",
            in_sig=[np.complex64],
            out_sig=[np.complex64],
        )
        self.len_tag_key = pmt.intern(len_tag_key)
        self.eob_key = pmt.intern("tx_eob")
        self.rem = 0

    def work(self, input_items, output_items):
        in0 = input_items[0]
        out0 = output_items[0]
        n = len(in0)
        out0[:] = in0

        tags = self.get_tags_in_window(0, 0, n, self.len_tag_key)
        tag_map = {t.offset - self.nitems_read(0): pmt.to_long(t.value) for t in tags}

        for i in range(n):
            if i in tag_map:
                self.rem = tag_map[i]
            if self.rem > 0:
                self.rem -= 1
                if self.rem == 0:
                    self.add_item_tag(0, self.nitems_written(0) + i, self.eob_key, pmt.PMT_T)
        return n
