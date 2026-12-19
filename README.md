# HA ONVIF

An unofficial, HACS-installable version of Home Assistant's ONVIF integration with a compatibility fix for IP cameras that require specific XML namespace prefixes.

## Purpose

Some ONVIF camera firmwares reject SOAP requests that use generated XML namespace prefixes such as `ns0`, even when the namespace URI is correct. The compatibility client registers fixed ONVIF namespace prefixes before sending requests. The namespace URIs, authentication, operation parameters, and underlying library remain unchanged.

The fix was tested with `onvif-zeep-async==4.3.0` against a JOOAN camera (firmware `JA-Q7GS_03.03.31.24`): service discovery, device information, capabilities, media profiles and RTSP URI requests succeeded. Home Assistant setup, live video and audio have since been verified. Version 1.0.1 uses `tev` for the events namespace, which the same firmware requires: direct `GetEventProperties` and `CreatePullPointSubscription` requests succeeded with `tev` and failed with `tdv`. Delivery of motion events in Home Assistant still needs to be verified.

## Compatibility

- Upstream base: Home Assistant Core 2026.12.2.
- Integration domain: `onvif`.
- English translation included.
- The custom component **replaces** the built-in ONVIF integration when loaded, so it affects all ONVIF devices in the same Home Assistant process. The compatibility client changes XML prefixes process-wide in the ONVIF library; it does not modify any installed dependency files.
- Other Home Assistant Core versions have not been tested. Review compatibility before upgrading.

## Installation

1. In HACS, open the three-dot menu and select **Custom repositories**.
2. Add `https://github.com/ragnarlotus/ha-onvif` as an **Integration**.
3. Download the integration and restart Home Assistant.
4. Add or configure the **ONVIF** integration using your device's hostname, port and credentials.

To return to the original integration, remove this custom component using HACS and restart Home Assistant. Existing ONVIF configuration entries use the same domain.

## Upstream and license

Based on [Home Assistant Core 2026.12.2 — ONVIF](https://github.com/home-assistant/core/tree/2026.12.2/homeassistant/components/onvif). The initial source import retains upstream code and the Apache License 2.0. This independent repository modifies the integration packaging (manifest and English localization) and adds the namespace compatibility client. All original upstream contributors retain their respective copyrights.

This repository is not affiliated with or supported by Home Assistant or the camera manufacturer.
