import json
import os
from pathlib import Path

"""
    the point of this file is to provide basic ruleset parsing to allow analysis of
    which data layers can be excluded from our dataset. the file has functions to 
    perform the following tasks:

    - list the attributes across all species jsons that are associated with each data 
      layer link
        * list_attrs_by_link()
    - list all attributes whose values are not None (null) or False (false), or empty, thus 
      indicating which attributes are actually factored in when generating the maps
        * extract_non_null_layers()
    - identify the hydrography rasters used by a model
        * extract_hydro_layers()
    - count how many species use each attribute, data layer, and hydrography raster
    - remove an indicated field from a python dict, to be used when trimming unused 
      fields from the jsons
        * remove_fld()
    - convert a python dict to a json and rewrite it back to a specified (existing) 
      file
        * rewrite_json_to_file()

    note that more analysis is needed to determine what each attribute actually refers
    to within each layer. additionally, before any data layers can be completely ruled
    out, the extract_non_null_layers() method must be applied to every supported species'
    jsons to make sure we are not accidentally removing data that we do actually need.

    only northwest models are considered when determining layer usage.
    each species is counted once per attribute or layer, even if multiple
    models for that species use it.
"""

HYDRO_LAYERS = [
    "s0t1v0n0",
    "s0t1v0n1",
    "s0t1v1n1",
    "s0t1v2n0",
    "s0t1v2n1",
    "s0t2v0n0",
    "s0t2v0n1",
    "s0t3v0n0",
    "s1t1v0n0",
    "s1t1v0n1",
    "s1t1v1n1",
    "s1t1v2n0",
    "s1t1v2n1",
    "s1t2v0n0",
    "s1t2v0n1",
    "s1t3v0n0",
    "s2t1v0n0",
    "s2t1v0n1",
    "s2t2v0n0",
    "s2t2v0n1",
    "s2t3v0n0"
]

"""
    finds the attributes associated with each data layer link.
    known limitations: 
    - intPercentCanopy is incorrectly attributed to the HUCs
      data layer in all of the species json files, even though it should be attributed
      to the percent canopy link.
    - additionally, the ascent layer is seemingly missing
    next steps: search for the metadata for what each attribute actually means 
"""
def list_attrs_by_link(data_json: dict, linked_attrs: dict[str, list]):

    # we're looking through the input layers obj in the json.
    # recall that this is structured "attr": "link"
    # so, the value in sata_json will turn into the key in
    # our dict
    for key, value in data_json.items():
        if isinstance(value, dict):
            list_attrs_by_link(value, linked_attrs)
            continue

        # if we don't have the link already
        if not value in linked_attrs:
            linked_attrs.update({value: []})

        # check if we've already added that attribute to the list.
        # since we're repeating this across files, we don't want duplicates
        aa = linked_attrs[value]
        if not key in aa:
            aa.append(key)
            linked_attrs[value] = aa

"""
    helper function to check if a value is contained within a list of tuples; 
    in particular, this function checks whether the value is the SECOND entry 
    in any of the tuples. 
    
    note that the function will not check whether the value is 
    contained in the first entry of any of the tuples.
"""
def value_in_tuple_list(l: list, val: str):
    for _, v in l:
        if val == v:
            return True

    return False

"""
    takes in a model dict and updates running_list to hold the fields that are 
    actually used (i.e., those whose values are not None, Empty, or False).

    note that running_list is a list of (src_file: str, attr: str) tuples, which
    necessitates the use of the specialized value_in_tuple_list() function.
"""
def extract_non_null_layers(d: dict, running_list: list, file: str):
    for key, value in d.items():
        # should confirm: are None and False both indicative that a layer / 
        # attribute isn't used?
        if (value is not None and value is not False 
            and value not in ("", [], {})
            and not (value_in_tuple_list(running_list, key))):
            running_list.append((file, key))

    return running_list


"""
    determines which hydrography rasters are used by a model.

    assumptions:
    - null salinity indicates all salinities
    - null velocity indicates all velocities
    - velocity only applies to flowing water
    - both n0 and n1 are included for now
"""
def extract_hydro_layers(d: dict):
    layers = set()

    salinity = {
        None: "s0",
        "All Types": "s0",
        "Freshwater Only": "s1",
        "Brackish Only": "s2",
        "Brackish Water Only": "s2",
        "Brackish/Saltwater Only": "s2",
        "Marine Only": "s2"
    }

    velocity = {
        None: "v0",
        "All Types": "v0",
        "Fast Only": "v1",
        "Slow Only": "v2"
    }

    if not (d.get("ysnHydroFW") or d.get("ysnHydroOW")
            or d.get("ysnHydroWV")):
        return layers

    s = salinity[d.get("strSalinity")]

    if d.get("ysnHydroFW"):
        v = velocity[d.get("strStreamVel")]
        layers.update(layer for layer in HYDRO_LAYERS
                      if layer.startswith(s + "t1" + v))

    if d.get("ysnHydroOW"):
        layers.update(layer for layer in HYDRO_LAYERS
                      if layer.startswith(s + "t2v0"))

    if d.get("ysnHydroWV"):
        layers.update(layer for layer in HYDRO_LAYERS
                      if layer.startswith(s + "t3v0"))

    return layers

"""
    removes indicated field from a dictionary representing a JSON ruleset,
    if the field is present
"""
def remove_fld(data_json: dict, fld: str):
    if fld in data_json:
        data_json.pop(fld)

"""
    rewrites the file at the indicated path to contain the contents
    of the inputted dict. the dict should represent the ruleset we want
    to use.
"""
def rewrite_json_to_file(data_json: dict, file_path: str):
    converted_str = json.dumps(data_json)

    with open(file_path, "w") as file:
        file.write(converted_str)

"""
    some simple proof-of-concept runs of the above utility functions
    counts how many species use each attribute, data layer, and hydrography raster
"""
def main():
    species_info = {}

    used_layers = []

    linked_attrs: dict[str, list] = {}

    # attributes associated with each data layer (based on input_layer dictionary)
    layer_attrs = {
        "GAP Land Cover": [
            "PrimEcoSys", "AuxEcoSys"
        ],
        "Human Impact Avoidance": [
            "strAvoid", "ysnUrbanExclude", "ysnUrbanInclude"
        ],
        "Forest Edge": [
            "intEdgeEcoWidth", "strEdgeType",
            "strForIntBuffer", "strUseForInt"
        ],
        "Forest/Open + Shrubland/Woodland": [
            "intEdgeEcoWidth", "strEdgeType"
        ],
        "Elevation": [
            "intElevMin", "intElevMax"
        ],
        "Slope": [
            "intSlopeMin", "intSlopeMax"
        ],
        "Hydrography": [
            "ysnHydroFW", "ysnHydroOW", "ysnHydroWV",
            "intIntoBuffFW", "intFromBuffFW",
            "intIntoBuffOW", "intFromBuffOW",
            "intIntoBuffWV", "intFromBuffWV",
            "strSalinity", "strStreamVel"
        ],
        "Canopy Cover": [
            "intPercentCanopy"
        ]
    }

    attr_counts = {}
    layer_counts = dict.fromkeys(layer_attrs, 0)

    hydro_counts = dict.fromkeys(HYDRO_LAYERS, 0)

    total_species = 0
    total_models = 0

    for folder in os.listdir("./starter_script/data/species"):
    # track used attributes and hydrography rasters per species
        species_attrs = []
        species_hydro = set()
        has_nw_model = False

        if not os.path.isdir("./starter_script/data/species/" + folder):
            continue

        for file in os.listdir("./starter_script/data/species/" + folder):
            if file.endswith(".json"):
                with open(Path("./starter_script/data/species/" + folder + "/" + file), "r") as f:
                    species_info = json.load(f)

                for name, m in species_info["models"].items():
                    # only consider northwest models
                    if m.get("Region") != "Northwest":
                        continue

                    has_nw_model = True
                    total_models += 1

                    used_layers = extract_non_null_layers(m, used_layers, file)
                    species_attrs = extract_non_null_layers(m, species_attrs, file)
                    species_hydro.update(extract_hydro_layers(m))

                list_attrs_by_link(species_info["input_layers"], linked_attrs)

        if not has_nw_model:
            continue

        total_species += 1

        # count each attribute once per species
        for _, attr in species_attrs:
            attr_counts[attr] = attr_counts.get(attr, 0) + 1

        # count each data layer once per species
        for layer, attrs in layer_attrs.items():
            if any(value_in_tuple_list(species_attrs, attr) for attr in attrs):
                layer_counts[layer] += 1

        # count each hydrography raster once per species
        for layer in species_hydro:
            hydro_counts[layer] = hydro_counts.get(layer, 0) + 1

    with open("./starter_script/util/ruleset-parsing.txt", "w") as file:
        file.write("Unique used attributes (first occurrence):\n")

        file.writelines(f'{i+1}: {used_layers[i]}\n' for i in range(len(used_layers)))

        file.write("\nlinked attrs:\n")
        file.writelines(f'{key}: {val}\n' for key, val in linked_attrs.items())

        file.write("\nTotal species and models:\n")
        file.write(f'Species: {total_species}\n')
        file.write(f'Northwest models: {total_models}\n')

        file.write("\nAttribute totals:\n")
        for layer, attrs in layer_attrs.items():
            file.write(f'{layer}:\n')
            for attr in attrs:
                file.write(f'    {attr}: {attr_counts.get(attr, 0)}/{total_species}\n')

        file.write("\nData layer totals:\n")
        file.writelines(f'{key}: {val}/{total_species}\n' for key, val in layer_counts.items())

        file.write("\nHydrography layer totals:\n")
        file.writelines(f'{key}: {val}/{total_species}\n' for key, val in hydro_counts.items())

        file.write("\nPreliminary required hydrography layers:\n")
        for key, val in hydro_counts.items():
            if val > 0:
                file.write(f'{key}\n')

        total_hydro = sum(val > 0 for val in hydro_counts.values())
        file.write(f'\nTotal hydrography layers used: {total_hydro}/{len(hydro_counts)}\n')

if __name__ == "__main__":
    main()