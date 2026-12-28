def test_detecta_comando_sospechoso(mcctl):
    d = mcctl.Detector()
    alerts = d.analyze("[12:00:00 INFO]: Steve issued server command: /op Steve", "survival")
    assert any(sev == "CRITICA" and "Operator" in desc for sev, _, desc in alerts)
    assert d.get_player_activity("Steve")[0] == "Comandos"


def test_detecta_tps_bajo(mcctl):
    alerts = mcctl.Detector().analyze("Overall : 7.5 TPS", "survival")
    assert ("ALTA", "survival", "TPS bajo: 7.5") in alerts


def test_linea_normal_sin_alertas(mcctl):
    d = mcctl.Detector()
    assert d.analyze("[12:00:00 INFO]: Alex joined the game", "survival") == []
    assert d.get_player_activity("Alex")[0] == "Conectado"


def test_historial_limitado(mcctl):
    d = mcctl.Detector()
    for _ in range(250):
        d.analyze("Can't keep up! Is the server overloaded?", "s")
    assert len(d.alerts) == 200
