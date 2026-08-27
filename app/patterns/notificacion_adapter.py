from abc import ABC, abstractmethod
from typing import Optional


class NotificacionService(ABC):
    """
    Target del patrón Adapter (estructural).

    Interfaz que espera nuestra aplicación. ReservaService solo conoce
    este contrato, sin importar el proveedor real de notificaciones.
    """

    @abstractmethod
    def enviar(self, destinatario: str, asunto: str, mensaje: str) -> bool:
        pass


# ---- Adaptees: SDKs de proveedores externos simulados ----

class EmailProviderExterno:
    """Simula el SDK de un proveedor externo de correo (ej. SendGrid)."""

    def send_email(self, to_address: str, subject_line: str, html_body: str) -> dict:
        print(f"[EmailProviderExterno] Enviando correo a {to_address} | Asunto: {subject_line}")
        return {"status": "sent", "provider_id": "ext-12345"}


class SMSProviderExterno:
    """Simula el SDK de un proveedor externo de SMS (ej. Twilio)."""

    def dispatch_sms(self, phone_number: str, text: str) -> str:
        print(f"[SMSProviderExterno] Enviando SMS a {phone_number}")
        return "queued"


# ---- Adapters: traducen cada SDK externo hacia NotificacionService ----

class EmailNotificacionAdapter(NotificacionService):
    def __init__(self, proveedor: Optional[EmailProviderExterno] = None):
        self.proveedor = proveedor or EmailProviderExterno()

    def enviar(self, destinatario: str, asunto: str, mensaje: str) -> bool:
        resultado = self.proveedor.send_email(
            to_address=destinatario,
            subject_line=asunto,
            html_body=mensaje,
        )
        return resultado.get("status") == "sent"


class SMSNotificacionAdapter(NotificacionService):
    def __init__(self, proveedor: Optional[SMSProviderExterno] = None):
        self.proveedor = proveedor or SMSProviderExterno()

    def enviar(self, destinatario: str, asunto: str, mensaje: str) -> bool:
        resultado = self.proveedor.dispatch_sms(
            phone_number=destinatario,
            text=f"{asunto}: {mensaje}",
        )
        return resultado == "queued"
