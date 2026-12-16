# Meteor-Pass-Telemetry-Plotter
Reads `pass_telemetry.json` and `dataset.json` from SatDump Meteor-M passes to generate and save PNG charts for analog (`analog_tlm`) or digital (`digital_tlm`) telemetry across pass frames. Because it processes a single `pass_telemetry.json` file per pass, it will output either the analog or digital charts depending on which telemetry type is inside that file.

* **Analog Telemetry:** Creates both a combined overlay chart and a stacked subplot chart, automatically separating calibrated Kelvin (`K`) temperatures from raw ADC (`0–255`) sensor readings.
* **Digital Telemetry:** Plots a timeline of instrument state flags, highlighting any settings that changed mid-pass in red.
* **Metadata Tagging:** Automatically pulls the satellite name and UTC pass timestamp from `dataset.json` for chart titles and filenames.

Might be very simple, but it is indeed useful.
Currently only adjusted for the files that SatDump generates upon decoding. 
