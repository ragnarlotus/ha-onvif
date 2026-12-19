"""Compatibility with ONVIF devices that require fixed XML namespace prefixes.

Some cameras reject an otherwise valid SOAP request when a namespace uses an
automatically generated prefix such as ns0. Keep the namespace URIs unchanged
and use the prefixes expected by these devices.
"""

from onvif import client

# Use the ONVIF prefixes advertised by affected devices, preserving the
# standard namespace URI for each service.
_FIXED_NAMESPACES = {
    "tt": "http://www.onvif.org/ver10/schema",
    "tds": "http://www.onvif.org/ver10/device/wsdl",
    "trt": "http://www.onvif.org/ver10/media/wsdl",
    "tptz": "http://www.onvif.org/ver20/ptz/wsdl",
    "tev": "http://www.onvif.org/ver10/events/wsdl",
    "timg": "http://www.onvif.org/ver20/imaging/wsdl",
    "tan": "http://www.onvif.org/ver20/analytics/wsdl",
    "tmd": "http://www.onvif.org/ver10/deviceIO/wsdl",
    "tdn": "http://www.onvif.org/ver10/network/wsdl",
}


class FixedNamespaceZeepClient(client.ZeepAsyncClient):
    """Use fixed prefixes for authenticated and unauthenticated SOAP clients."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for prefix, namespace in _FIXED_NAMESPACES.items():
            self.set_ns_prefix(prefix, namespace)


def apply_namespace_compatibility() -> None:
    """Install the compatibility client for this process's ONVIF library."""
    if client.ZeepAsyncClient is not FixedNamespaceZeepClient:
        client.ZeepAsyncClient = FixedNamespaceZeepClient
