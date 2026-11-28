VALIDATOR ?= gtfs-validator-cli.jar
.PHONY: all osm shapes fares gtfs validate
all: shapes fares gtfs
osm:      ; python3 scripts/fetch_osm.py
shapes:   ; python3 scripts/build_shapes.py
fares:    ; python3 scripts/compute_fares.py && python3 scripts/build_fare_charts.py
gtfs:     ; python3 scripts/build_gtfs.py
validate: ; java -jar $(VALIDATOR) -i release/indian-railways-gtfs-vb.zip -o release/validation --country_code in
