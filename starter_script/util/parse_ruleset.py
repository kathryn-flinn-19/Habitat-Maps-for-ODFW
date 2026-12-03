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
    - list all attributes whose values are not None (null) or False (false), thus 
      indicating which attributes are actually factored in when generating the maps
        * extract_non_null_layers()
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
"""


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
    actually used (i.e., those whose values are not None or False).

    note that running_list is a list of (src_file: str, attr: str) tuples, which
    necessitates the use of the specialized value_in_tuple_list() function.
"""
def extract_non_null_layers(d: dict, running_list: list, file: str):
    for key, value in d.items():
        # should confirm: are None and False both indicative that a layer / 
        # attribute isn't used?
        if (value is not None and value is not False 
            and not (value_in_tuple_list(running_list, key))):
            running_list.append((file, key))

    return running_list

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

def fix_hydro_layer(model: dict) -> list:
    layers = [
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
    "s2t3v0n0",
    ]

    # need to investigate --- all flowing water is a superset of all standing water, right?
    # because there's a layer for all flowing water minus the standing water, so I believe
    # that this must be true

    # ... again I must ask myself. if we don't exclude standing water in the fw layer, is
    # it necessary to include the standing water layer? especially bc the standing water layer
    # will not exclude flowing water... but then we have to wonder what speeds are included......... 

    # when narrowing down the layers, I think we should check water salinity first. 
        # all = delete everything not s0. 
        # fresh = delete everything not s1. 
        # brackish = delete everything not s2.
    # this seems to trim it down the most, no?
    
    match model["strSalinity"]:
        case "All Types":
            layers = [l for l in layers if "s0" in l]
        case "Freshwater Only":
            layers = [l for l in layers if "s1" in l]
        case "Brackish/Saltwater Only":
            layers = [l for l in layers if "s2" in l]
        case None:
            layers = []
            return layers       # no layers used in this model; cut it off now

    # NOW check the ysnHydro- vals
    # FW = false --> remove t1
    # else, FW = true; then:
        # strStreamVel = all --> remove t1 & !v0 (anything flowing that masks a certain speed)
        # elif strStreamVel = fast --> remove t1 & !v1 (anything flowing that doesn't mask slow water)
        # else strStreamVel = slow:
            # OW = true --> remove t1v2 & !n0 
            # OW = false --> remove t1v2 & !n1

    if model["ysnHydroFW"] == False:
        # no flowing water
        layers = [l for l in layers if "t1" not in l]
    else:
        match model["strStreamVel"]:
            # I think this is equivalent to 'All Types'?
            # I can't seem to find any species that has strStreamVel = 'All Types',
            # even though the USGS report implies that it should be a possible
            # value. And it doesn't make sense to have flowing water included
            # but no velocity specified, UNLESS it's BECAUSE all speeds are fine.
            case None:      
                # want to remove any layers that mask moving water. note that
                # this keeps in standing water and wet veg, which will be handled 
                # below
                layers = [l for l in layers if "v0" in l]
            case "Fast Only":
                # make sure we don't accidentally exclude wv. not sure if this
                # is actually needed here, but this will be checked below too.
                # note that standing water is masked out of the "fast water only"
                # layer by default, which is why it's okay to exclude standing
                # water layers here.
                layers = [l for l in layers if "v1" in l or "t3" in l]
            case "Slow Only":
                # need to check whether standing water should be removed LATER, 
                # since it has v0. so, keep in standing water for now. 
                layers = [l for l in layers if "v2" in l or "t3" in l or "t2" in l]

    # OW = false --> remove t2
    # else, OW = true; then:
        # strStreamVel != null: remove t2v0 & !n0
        # strStreamVel = null: remove t1
    if model["ysnHydroOW"] == False:
        # no standing water --- exclude anything with standing water
        layers = [l for l in layers if "t2" not in l]
        if model["ysnHydroFW"] == True:
            # keep flowing water with standing water masked, plus keep WV. 
            layers = [l for l in layers if ("t1" in l and "n0" not in l) or "t3" in l]
    else:
        # we DO have standing water
        if model["ysnHydroFW"] == False:
            # no flowing water. the only -v0n0 layers that should be left by this
            # point are wet veg and standing water, since all flowing water 
            # layers should have been trimmed out by the FW checking.
            layers = [l for l in layers if "v0n0" not in l or "t3" in l]
        else:
            # flowing water IS included; take out layers that mask flowing water
            # OR standing water, since both are evidently included here
            layers = [l for l in layers if "n1" not in l]

    # WV = false --> remove t3
        # else, WV = true; do nothing, since WV is handled / masked separately from OW/FW
    if model["ysnHydroWV"] == False:
        # no wet veg; remove wet veg (t3) layers
        layers = [l for l in layers if "t3" not in l]

    # question: do we need both of the following layers?
    #   1. all flowing water, no masks
    #   2. all standing water, no masks
    # because there are separate layers for the FW and OW categories that mask 
    # the other categories, so I feel like these two are redundant? But, if they're
    # redundant, why would both be included? 
    return layers

# question: how are we going to associate the intIntoBuff- and intFromBuff- for each layer?

def print_hydro_attrs_to_file(model: dict, file: Path):
    with open(file, "a") as f:
        f.writelines(f'ysnHydroFW: {model["ysnHydroFW"]}\nysnHydroOW: {model["ysnHydroOW"]}\n')
        f.writelines(f'ysnHydroWV: {model["ysnHydroWV"]}\nstrStreamVel: {model["strStreamVel"]}\n')
        f.writelines(f'strSalinity: {model["strSalinity"]}\n\n')

"""
    some simple proof-of-concept runs of the above utility functions
"""
def main():
    with open("./starter_script/util/hydro_data.txt", "w") as f:
        f.truncate(0)
    
    species_info = {}

    used_layers = []

    linked_attrs: dict[str, list] = {}

    for folder in os.listdir("./starter_script/data/species"):
        for file in os.listdir("./starter_script/data/species/" + folder): 
            if file.endswith(".json"):
                with open(Path("./starter_script/data/species/" + folder + "/" + file), "r") as f:
                    species_info = json.load(f)

                # finding hydro layers and printing out some information to confirm their
                # correctness.
                for name, model in species_info["models"].items():
                    used_layers = extract_non_null_layers(model, used_layers, file)

                    if model["Region"] == "Northwest":
                        water_layers = fix_hydro_layer(model)
                        with open("./starter_script/util/hydro_data.txt", "a") as f:
                            f.writelines(f"file: {folder}, model: {name}, layer(s): {water_layers}\n")

                        print_hydro_attrs_to_file(model, Path("./starter_script/util/hydro_data.txt"))

                        # checking if -Buff values differ for OW and FW where they're both included ---
                        # will help us determine how to handle species whose models include both FW and OW,
                        # since some layers include both water types.
                        if (model["intFromBuffOW"] != model["intFromBuffFW"] 
                            and model["ysnHydroOW"] == model["ysnHydroFW"]):
                            f.writelines(f"{folder}-{name} FromOW: {model["intFromBuffOW"]} vs FromFW: {model["intFromBuffFW"]}")
                        
                        if (model["intIntoBuffOW"] != model["intIntoBuffFW"]
                            and model["ysnHydroOW"] == model["ysnHydroFW"]):
                            f.writelines(f"{folder}-{name} FromOW: {model["intIntoBuffOW"]} vs FromFW: {model["intIntoBuffFW"]}")

                list_attrs_by_link(species_info["input_layers"], linked_attrs)                
    
    with open("./starter_script/util/ruleset-parsing.txt", "w") as file:
        file.write("Unique used layers:\n")
        
        file.writelines(f'{i+1}: {used_layers[i]}\n' for i in range(len(used_layers)))

        file.write("linked attrs:\n")
        file.writelines(f'{key}: {val}\n' for key, val in linked_attrs.items())

if __name__ == "__main__":
    main()