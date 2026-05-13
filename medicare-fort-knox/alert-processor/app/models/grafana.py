from pydantic import BaseModel
from typing import Dict, List, Optional, Any


class Alert(BaseModel):
    status: Optional[str] = None
    labels: Dict[str, Any] = {}
    annotations: Dict[str, Any] = {}

    startsAt: Optional[str] = None
    endsAt: Optional[str] = None

    fingerprint: Optional[str] = None

    silenceURL: Optional[str] = None
    dashboardURL: Optional[str] = None
    panelURL: Optional[str] = None

    values: Optional[Dict[str, Any]] = None
    valueString: Optional[str] = None


class GrafanaWebhookPayload(BaseModel):
    receiver: Optional[str] = None
    status: Optional[str] = None

    alerts: List[Alert] = []

    groupLabels: Dict[str, Any] = {}
    commonLabels: Dict[str, Any] = {}
    commonAnnotations: Dict[str, Any] = {}

    externalURL: Optional[str] = None

    title: Optional[str] = None
    message: Optional[str] = None
    state: Optional[str] = None
