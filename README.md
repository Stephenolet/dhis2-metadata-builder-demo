# DHIS2 Metadata Builder Pattern, Synthetic Demo

This offline example demonstrates how a metadata setup workflow can assemble a JSON preview from fictional organisation units and programme elements. It is a synthetic rewrite inspired by the DHIS2 implementation materials of a humanitarian programme.

The tool writes a local JSON file only. It has no login fields, no HTTP client, no post command, and no live organisation-unit names or UIDs. The example identifiers are fictional placeholders and are not safe to use on a DHIS2 server.

Run `python build_demo_metadata.py --output outputs/demo-metadata.json` from this folder. Review the JSON as an educational example only.
