#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Not titled yet
# Author: pi
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from PyQt5 import QtCore
from gnuradio import analog
import math
from gnuradio import blocks, gr
from gnuradio import digital
from gnuradio import filter
from gnuradio.filter import firdes
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import network
from gnuradio import pdu
from gnuradio import soapy
import rx_tx_epy_block_0 as epy_block_0  # embedded python block
import rx_tx_epy_block_1 as epy_block_1  # embedded python block
import satellites.components.deframers
import sip
import threading



class rx_tx(gr.top_block, Qt.QWidget):

    def __init__(self, baud_rate=9600):
        gr.top_block.__init__(self, "Not titled yet", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Not titled yet")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "rx_tx")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Parameters
        ##################################################
        self.baud_rate = baud_rate

        ##################################################
        # Variables
        ##################################################
        self.mod_index = mod_index = 0.5
        self.samp_rate = samp_rate = 2e6
        self.freq_deviation = freq_deviation = (mod_index * baud_rate) / 2
        self.tx_freq = tx_freq = 436.5e6
        self.sensitivity = sensitivity = (2 * math.pi * freq_deviation) / samp_rate
        self.rx_offset = rx_offset = 1000
        self.rx_freq = rx_freq = 435e6
        self.loop_bandwidth = loop_bandwidth = 0.0628
        self.frequency_correction = frequency_correction = 7
        self.expected_ted_gain = expected_ted_gain = 0.1
        self.TED_gain = TED_gain = 0.11
        self.RX_FREQ = RX_FREQ = 434.999999e6
        self.Decimation = Decimation = 5

        ##################################################
        # Blocks
        ##################################################

        self._TED_gain_range = qtgui.Range(0, 1, 0.01, 0.11, 200)
        self._TED_gain_win = qtgui.RangeWidget(self._TED_gain_range, self.set_TED_gain, "TED_gain", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._TED_gain_win)
        self.soapy_rtlsdr_source_0 = None
        dev = 'driver=rtlsdr'
        stream_args = 'bufflen=16384'
        tune_args = ['']
        settings = ['']

        def _set_soapy_rtlsdr_source_0_gain_mode(channel, agc):
            self.soapy_rtlsdr_source_0.set_gain_mode(channel, agc)
            if not agc:
                  self.soapy_rtlsdr_source_0.set_gain(channel, self._soapy_rtlsdr_source_0_gain_value)
        self.set_soapy_rtlsdr_source_0_gain_mode = _set_soapy_rtlsdr_source_0_gain_mode

        def _set_soapy_rtlsdr_source_0_gain(channel, name, gain):
            self._soapy_rtlsdr_source_0_gain_value = gain
            if not self.soapy_rtlsdr_source_0.get_gain_mode(channel):
                self.soapy_rtlsdr_source_0.set_gain(channel, gain)
        self.set_soapy_rtlsdr_source_0_gain = _set_soapy_rtlsdr_source_0_gain

        def _set_soapy_rtlsdr_source_0_bias(bias):
            if 'biastee' in self._soapy_rtlsdr_source_0_setting_keys:
                self.soapy_rtlsdr_source_0.write_setting('biastee', bias)
        self.set_soapy_rtlsdr_source_0_bias = _set_soapy_rtlsdr_source_0_bias

        self.soapy_rtlsdr_source_0 = soapy.source(dev, "fc32", 1, '',
                                  stream_args, tune_args, settings)

        self._soapy_rtlsdr_source_0_setting_keys = [a.key for a in self.soapy_rtlsdr_source_0.get_setting_info()]

        self.soapy_rtlsdr_source_0.set_sample_rate(0, samp_rate)
        self.soapy_rtlsdr_source_0.set_frequency(0, rx_freq)
        self.soapy_rtlsdr_source_0.set_frequency_correction(0, 0)
        self.set_soapy_rtlsdr_source_0_bias(bool(False))
        self._soapy_rtlsdr_source_0_gain_value = 20
        self.set_soapy_rtlsdr_source_0_gain_mode(0, bool(False))
        self.set_soapy_rtlsdr_source_0_gain(0, 'TUNER', 20)
        self.soapy_hackrf_sink_0 = None
        dev = 'driver=hackrf'
        stream_args = ''
        tune_args = ['']
        settings = ['']

        self.soapy_hackrf_sink_0 = soapy.sink(dev, "fc32", 1, '',
                                  stream_args, tune_args, settings)
        self.soapy_hackrf_sink_0.set_sample_rate(0, samp_rate)
        self.soapy_hackrf_sink_0.set_bandwidth(0, 0)
        self.soapy_hackrf_sink_0.set_frequency(0, tx_freq)
        self.soapy_hackrf_sink_0.set_gain(0, 'AMP', False)
        self.soapy_hackrf_sink_0.set_gain(0, 'VGA', min(max(16, 0.0), 47.0))
        self.satellites_endurosat_deframer_1_0 = satellites.components.deframers.endurosat_deframer(syncword_threshold=0, options="")
        self.satellites_ax25_deframer_1 = satellites.components.deframers.ax25_deframer(g3ruh_scrambler=True, options="")
        self.qtgui_waterfall_sink_x_0 = qtgui.waterfall_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_waterfall_sink_x_0.set_update_time(0.10)
        self.qtgui_waterfall_sink_x_0.enable_grid(False)
        self.qtgui_waterfall_sink_x_0.enable_axis_labels(True)



        labels = ['', '', '', '', '',
                  '', '', '', '', '']
        colors = [0, 0, 0, 0, 0,
                  0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
                  1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_waterfall_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_waterfall_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_waterfall_sink_x_0.set_color_map(i, colors[i])
            self.qtgui_waterfall_sink_x_0.set_line_alpha(i, alphas[i])

        self.qtgui_waterfall_sink_x_0.set_intensity_range(-140, 10)

        self._qtgui_waterfall_sink_x_0_win = sip.wrapinstance(self.qtgui_waterfall_sink_x_0.qwidget(), Qt.QWidget)

        self.top_layout.addWidget(self._qtgui_waterfall_sink_x_0_win)
        self.pdu_pdu_to_stream_x_0 = pdu.pdu_to_stream_b(pdu.EARLY_BURST_BALK, 64)
        self.network_socket_pdu_0_1 = network.socket_pdu('UDP_CLIENT', '127.0.0.1', '2003', 10000, False)
        self.network_socket_pdu_0 = network.socket_pdu('UDP_SERVER', "127.0.0.2", '2000', 10000, False)
        self._loop_bandwidth_range = qtgui.Range(0, 1, 0.0001, 0.0628, 200)
        self._loop_bandwidth_win = qtgui.RangeWidget(self._loop_bandwidth_range, self.set_loop_bandwidth, "'loop_bandwidth'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._loop_bandwidth_win)
        self._frequency_correction_range = qtgui.Range(0, 100, 1, 7, 200)
        self._frequency_correction_win = qtgui.RangeWidget(self._frequency_correction_range, self.set_frequency_correction, "frequency correction", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._frequency_correction_win)
        self.freq_xlating_fir_filter_xxx_0 = filter.freq_xlating_fir_filter_ccc(Decimation, firdes.low_pass(1,samp_rate,samp_rate/(2*Decimation), 1000), rx_offset, samp_rate)
        self.filter_fft_low_pass_filter_0 = filter.fft_filter_ccc(1, firdes.low_pass(1, (samp_rate // Decimation), (freq_deviation*5), 1e3, window.WIN_RECTANGULAR, 6.76), 1)
        self._expected_ted_gain_range = qtgui.Range(0.01, 1, 0.01, 0.1, 200)
        self._expected_ted_gain_win = qtgui.RangeWidget(self._expected_ted_gain_range, self.set_expected_ted_gain, "'expected_ted_gain'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._expected_ted_gain_win)
        self.epy_block_1 = epy_block_1.pdu_ax25_byte_prepender_filter()
        self.epy_block_0 = epy_block_0.pdu_second_byte_filter()
        self.digital_symbol_sync_xx_0 = digital.symbol_sync_ff(
            digital.TED_EARLY_LATE,
            (((samp_rate // Decimation) // baud_rate)),
            0.0628,
            1,
            TED_gain,
            1.5,
            1,
            digital.constellation_bpsk().base(),
            digital.IR_MMSE_8TAP,
            128,
            [])
        self.digital_gfsk_mod_0 = digital.gfsk_mod(
            samples_per_symbol=(int(samp_rate // baud_rate)),
            sensitivity=sensitivity,
            bt=0.5,
            verbose=False,
            log=False,
            do_unpack=True)
        self.blocks_message_debug_0_0_0 = blocks.message_debug(True, gr.log_levels.info)
        self.blocks_message_debug_0_0 = blocks.message_debug(True, gr.log_levels.info)
        self.blocks_message_debug_0 = blocks.message_debug(True, gr.log_levels.info)
        self.analog_quadrature_demod_cf_0 = analog.quadrature_demod_cf(((samp_rate//Decimation)/(2*math.pi*freq_deviation)))
        self._RX_FREQ_range = qtgui.Range(430e6, 440e6, .5e6, 434.999999e6, 200)
        self._RX_FREQ_win = qtgui.RangeWidget(self._RX_FREQ_range, self.set_RX_FREQ, "RX_FREQ", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._RX_FREQ_win)


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.epy_block_0, 'out'), (self.blocks_message_debug_0_0_0, 'print'))
        self.msg_connect((self.epy_block_0, 'out'), (self.network_socket_pdu_0_1, 'pdus'))
        self.msg_connect((self.epy_block_1, 'out'), (self.blocks_message_debug_0_0, 'print'))
        self.msg_connect((self.epy_block_1, 'out'), (self.network_socket_pdu_0_1, 'pdus'))
        self.msg_connect((self.network_socket_pdu_0, 'pdus'), (self.blocks_message_debug_0, 'print_pdu'))
        self.msg_connect((self.network_socket_pdu_0, 'pdus'), (self.pdu_pdu_to_stream_x_0, 'pdus'))
        self.msg_connect((self.satellites_ax25_deframer_1, 'out'), (self.epy_block_1, 'in'))
        self.msg_connect((self.satellites_endurosat_deframer_1_0, 'out'), (self.epy_block_0, 'in'))
        self.connect((self.analog_quadrature_demod_cf_0, 0), (self.digital_symbol_sync_xx_0, 0))
        self.connect((self.digital_gfsk_mod_0, 0), (self.soapy_hackrf_sink_0, 0))
        self.connect((self.digital_symbol_sync_xx_0, 0), (self.satellites_ax25_deframer_1, 0))
        self.connect((self.digital_symbol_sync_xx_0, 0), (self.satellites_endurosat_deframer_1_0, 0))
        self.connect((self.filter_fft_low_pass_filter_0, 0), (self.analog_quadrature_demod_cf_0, 0))
        self.connect((self.filter_fft_low_pass_filter_0, 0), (self.qtgui_waterfall_sink_x_0, 0))
        self.connect((self.freq_xlating_fir_filter_xxx_0, 0), (self.filter_fft_low_pass_filter_0, 0))
        self.connect((self.pdu_pdu_to_stream_x_0, 0), (self.digital_gfsk_mod_0, 0))
        self.connect((self.soapy_rtlsdr_source_0, 0), (self.freq_xlating_fir_filter_xxx_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "rx_tx")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_baud_rate(self):
        return self.baud_rate

    def set_baud_rate(self, baud_rate):
        self.baud_rate = baud_rate
        self.set_freq_deviation((self.mod_index * self.baud_rate) / 2)
        self.digital_symbol_sync_xx_0.set_sps((((self.samp_rate // self.Decimation) // self.baud_rate)))

    def get_mod_index(self):
        return self.mod_index

    def set_mod_index(self, mod_index):
        self.mod_index = mod_index
        self.set_freq_deviation((self.mod_index * self.baud_rate) / 2)

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.set_sensitivity((2 * math.pi * self.freq_deviation) / self.samp_rate)
        self.analog_quadrature_demod_cf_0.set_gain(((self.samp_rate//self.Decimation)/(2*math.pi*self.freq_deviation)))
        self.digital_symbol_sync_xx_0.set_sps((((self.samp_rate // self.Decimation) // self.baud_rate)))
        self.filter_fft_low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate // self.Decimation), (self.freq_deviation*5), 1e3, window.WIN_RECTANGULAR, 6.76))
        self.freq_xlating_fir_filter_xxx_0.set_taps(firdes.low_pass(1,self.samp_rate,self.samp_rate/(2*self.Decimation), 1000))
        self.qtgui_waterfall_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.soapy_hackrf_sink_0.set_sample_rate(0, self.samp_rate)
        self.soapy_rtlsdr_source_0.set_sample_rate(0, self.samp_rate)

    def get_freq_deviation(self):
        return self.freq_deviation

    def set_freq_deviation(self, freq_deviation):
        self.freq_deviation = freq_deviation
        self.set_sensitivity((2 * math.pi * self.freq_deviation) / self.samp_rate)
        self.analog_quadrature_demod_cf_0.set_gain(((self.samp_rate//self.Decimation)/(2*math.pi*self.freq_deviation)))
        self.filter_fft_low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate // self.Decimation), (self.freq_deviation*5), 1e3, window.WIN_RECTANGULAR, 6.76))

    def get_tx_freq(self):
        return self.tx_freq

    def set_tx_freq(self, tx_freq):
        self.tx_freq = tx_freq
        self.soapy_hackrf_sink_0.set_frequency(0, self.tx_freq)

    def get_sensitivity(self):
        return self.sensitivity

    def set_sensitivity(self, sensitivity):
        self.sensitivity = sensitivity

    def get_rx_offset(self):
        return self.rx_offset

    def set_rx_offset(self, rx_offset):
        self.rx_offset = rx_offset
        self.freq_xlating_fir_filter_xxx_0.set_center_freq(self.rx_offset)

    def get_rx_freq(self):
        return self.rx_freq

    def set_rx_freq(self, rx_freq):
        self.rx_freq = rx_freq
        self.soapy_rtlsdr_source_0.set_frequency(0, self.rx_freq)

    def get_loop_bandwidth(self):
        return self.loop_bandwidth

    def set_loop_bandwidth(self, loop_bandwidth):
        self.loop_bandwidth = loop_bandwidth

    def get_frequency_correction(self):
        return self.frequency_correction

    def set_frequency_correction(self, frequency_correction):
        self.frequency_correction = frequency_correction

    def get_expected_ted_gain(self):
        return self.expected_ted_gain

    def set_expected_ted_gain(self, expected_ted_gain):
        self.expected_ted_gain = expected_ted_gain

    def get_TED_gain(self):
        return self.TED_gain

    def set_TED_gain(self, TED_gain):
        self.TED_gain = TED_gain
        self.digital_symbol_sync_xx_0.set_ted_gain(self.TED_gain)

    def get_RX_FREQ(self):
        return self.RX_FREQ

    def set_RX_FREQ(self, RX_FREQ):
        self.RX_FREQ = RX_FREQ

    def get_Decimation(self):
        return self.Decimation

    def set_Decimation(self, Decimation):
        self.Decimation = Decimation
        self.analog_quadrature_demod_cf_0.set_gain(((self.samp_rate//self.Decimation)/(2*math.pi*self.freq_deviation)))
        self.digital_symbol_sync_xx_0.set_sps((((self.samp_rate // self.Decimation) // self.baud_rate)))
        self.filter_fft_low_pass_filter_0.set_taps(firdes.low_pass(1, (self.samp_rate // self.Decimation), (self.freq_deviation*5), 1e3, window.WIN_RECTANGULAR, 6.76))
        self.freq_xlating_fir_filter_xxx_0.set_taps(firdes.low_pass(1,self.samp_rate,self.samp_rate/(2*self.Decimation), 1000))



def argument_parser():
    parser = ArgumentParser()
    parser.add_argument(
        "--baud-rate", dest="baud_rate", type=eng_float, default=eng_notation.num_to_str(float(9600)),
        help="Set baud_rate [default=%(default)r]")
    return parser


def main(top_block_cls=rx_tx, options=None):
    if options is None:
        options = argument_parser().parse_args()

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls(baud_rate=options.baud_rate)

    tb.start()
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
