from unittest.mock import Mock

from app.patterns.notificacion_adapter import (
    EmailNotificacionAdapter,
    SMSNotificacionAdapter,
    EmailProviderExterno,
    SMSProviderExterno,
)


def test_email_adapter_traduce_correctamente_y_retorna_true():
    proveedor_mock = Mock(spec=EmailProviderExterno)
    proveedor_mock.send_email.return_value = {"status": "sent", "provider_id": "abc"}

    adapter = EmailNotificacionAdapter(proveedor=proveedor_mock)
    resultado = adapter.enviar(
        destinatario="cliente@example.com",
        asunto="Reserva confirmada",
        mensaje="Tu reserva fue creada.",
    )

    assert resultado is True
    proveedor_mock.send_email.assert_called_once_with(
        to_address="cliente@example.com",
        subject_line="Reserva confirmada",
        html_body="Tu reserva fue creada.",
    )


def test_sms_adapter_traduce_correctamente_y_retorna_true():
    proveedor_mock = Mock(spec=SMSProviderExterno)
    proveedor_mock.dispatch_sms.return_value = "queued"

    adapter = SMSNotificacionAdapter(proveedor=proveedor_mock)
    resultado = adapter.enviar(
        destinatario="+573001234567",
        asunto="Reserva confirmada",
        mensaje="Tu reserva fue creada.",
    )

    assert resultado is True
    proveedor_mock.dispatch_sms.assert_called_once_with(
        phone_number="+573001234567",
        text="Reserva confirmada: Tu reserva fue creada.",
    )


def test_email_adapter_retorna_false_si_el_envio_falla():
    proveedor_mock = Mock(spec=EmailProviderExterno)
    proveedor_mock.send_email.return_value = {"status": "failed"}

    adapter = EmailNotificacionAdapter(proveedor=proveedor_mock)
    resultado = adapter.enviar("cliente@example.com", "Asunto", "Mensaje")

    assert resultado is False
