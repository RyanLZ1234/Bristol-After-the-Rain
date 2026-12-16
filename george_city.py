"""The Great George Street replacements share one footprint exclusion set."""
IDS={656842955,186393837,186393825,409874791,97658208,186393832,186393828,
     186393826,186393822,186393833,186393830,186393820,279840703,279840702,
     482116459,482116457,186393819,186393835,186393836,186393821,186393778,48937930,757461942,
     177171766,177171767,482116458,
     186393776,186393815,186393813,186393811,186393809,186393808}

def build():
    import kit,george_hall,george_steps,george_paty,george_bays
    import george_court,george_pave,george_props
    import brandon_house,brandon_faculty,brandon_park,brandon_villas
    for part in (george_hall,george_steps,george_paty,george_bays,
                 george_court,george_pave,george_props,brandon_house,brandon_faculty,brandon_park,brandon_villas):
        part.build()
        kit.flush()
