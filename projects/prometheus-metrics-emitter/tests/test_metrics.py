import unittest
from prom_emitter.metrics import MetricsRegistry

class TestPromEmitter(unittest.TestCase):
    def test_renders_prometheus_text_format(self) -> None:
        reg = MetricsRegistry()
        reg.inc("pipeline_rows_total", 120, layer="silver")
        reg.set_gauge("cdc_lag_seconds", 4.5, topic="orders")
        out = reg.render()
        self.assertIn('pipeline_rows_total{layer="silver"} 120.0', out)
        self.assertIn('cdc_lag_seconds{topic="orders"} 4.5', out)
