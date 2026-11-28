VALIDATOR ?= gtfs-validator-cli.jar
.PHONY: all osm shapes gtfs validate
all: shapes gtfs
osm:      ; python3 scripts/fetch_osm.py
shapes:   ; python3 scripts/build_shapes.py
gtfs:     ; python3 scripts/build_gtfs.py
validate: ; java -jar $(VALIDATOR) -i release/indian-railways-gtfs-vb-pilot.zip -o release/validation --country_code in
