import numpy as np
from gnuradio import gr
import pmt

class blk(gr.basic_block):
    def __init__(self, prepend_bytes=8, append_bytes=6):
        gr.basic_block.__init__(
            self,
            name="PDU Zero Padder",
            in_sig=None,
            out_sig=None
        )
        self.prepend_bytes = int(prepend_bytes)
        self.append_bytes = int(append_bytes)
        self.message_port_register_in(pmt.intern("pdus"))
        self.message_port_register_out(pmt.intern("pdus"))
        self.set_msg_handler(pmt.intern("pdus"), self.handle_msg)

    def handle_msg(self, msg):
        meta = pmt.car(msg)
        data = pmt.to_python(pmt.cdr(msg))
        prefix = np.zeros(self.prepend_bytes, dtype=np.uint8)
        suffix = np.zeros(self.append_bytes, dtype=np.uint8)
        padded = np.concatenate((prefix, data, suffix)).astype(np.uint8)
        out_pdu = pmt.cons(meta, pmt.to_pmt(padded))
        self.message_port_pub(pmt.intern("pdus"), out_pdu)
