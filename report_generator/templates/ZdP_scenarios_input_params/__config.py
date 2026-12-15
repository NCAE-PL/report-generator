from report_generator.base_component import BaseComponent

TRANSLATIONS = {
    "1_1_wegiel_brunatny_PL": "Węgiel brunatny",
    "2_1_wegiel_kamienny_PC": "Węgiel kamienny",
    "3_1_gaz_ziemny_CCGT": "Gaz ziemny (CCGT)",
    "3_2_gaz_ziemny_CCGT_CSS": "Gaz ziemny (CCGT+CSS)",
    "3_4_gaz_ziemny_TG": "Gaz ziemny (TG)",
    "4_1_jadrowa_PWR_EJ1": "Jądrowa PWR (EJ1)",
    "4_2_jadrowa_PWR_EJ2": "Jądrowa PWR (EJ2)",
    "5_1_wiatrowe_na_ladzie": "Wiatr (lądowa)",
    "5_2_wiatrowe_na_morzu": "Wiatr (morska)",
    "5_8_farmy_PV": "Farmy fotowoltaiczne",
    "5_4_wodne": "Wodne",
    "7_1_el_wodne_pompowe": "Wodne pompowe",
    "6_1_biomasa_stala": "Biomasa stała",
    "10_1_bateryjne_magazyny_ee": "Magazyny energii",
    "5_11_kolektory_sloneczne": "Kolektory słoneczne",
    "9_1_cieplownia_wegiel": "Ciepłownia - węgiel",
    "9_2_cieplownia_gaz": "Ciepłownia - gaz",
    "9_3_cieplownia_olej": "Ciepłownia - olej",
    "9_4_cieplownia_biomasa": "Ciepłownia - biomasa",
    "9_6_cieplownia_kot_elekro": "Ciepłownia - kocioł elektryczny",
    "9_8_cieplownia_PC": "Ciepłownia - pompa ciepła",
    "11_1_magazyny_ciepla_TTES": "Magazyny ciepła TTES",
    "11_2_magazyny_ciepla_PTES": "Magazyny ciepła PTES",
    "2_4_wegiel_kamienny_CHP": "Węgiel kamienny (CHP)",
    "3_3_gaz_ziemny_CHP_CCGT": "Gaz ziemny (CHP CCGT)",
    "4_3_male_reaktory_jadrowe_SMR": "Małe reaktory jądrowe (SMR)",
    "6_5_biomasa_stala_CHP": "Biomasa stała (CHP)",
    "30_1_gaz_ziemny_gaz_sieciowy": "Gaz ziemny (gaz sieciowy)",
    "30_2_biometan_gaz_sieciowy": "Biometan (gaz sieciowy)",
    "14_1_magazyny_wodoru_kawerny": "Magazyny wodoru (kawerny)",
    "8_1_elektrolizery": "Elektrolizery",
    "0_12_trans_ee": "Transport energii elektrycznej",
    # Fuels
    "gas_DH": "Gaz ziemny DH",
    "gas_NDH": "Gaz ziemny NDH",
    "biometan_DH": "Biometan DH",
    "oil_DH": "Olej opałowy DH",
    "oil_NDH": "Olej opałowy NDH",
    "diesel": "Diesel",
    "coal_DH": "Węgiel kamienny DH",
    "lignite_KSE": "Węgiel brunatny KSE",
    "biogas_DH": "Biogaz DH",
    "biomass_NDH": "Biomasa NDH",
    "waste_DH": "Odpady DH",
    "coal_NDH": "Węgiel kamienny NDH",
    "hydrogen": "Wodór",
    "biomass_wood_pellet_DH": "Biomasa - pellet drzewny DH",
    "biomass_DH": "Biomasa DH",
    # others
    "capex": "Nakłady inwestycyjne (CAPEX)",
    "opex": "Koszty operacyjne (OPEX)",
    "fuel": "Koszt paliwa",
    "emissions": "Koszt emisji",
    "transmission": "Koszt przesyłu",
}

ORDER = []

COLOR_MAP = {
    "1_1_wegiel_brunatny_PL": "#8B5A2B",
    "2_1_wegiel_kamienny_PC": "#2E2E2E",
    "3_1_gaz_ziemny_CCGT": "#D97742",
    "3_2_gaz_ziemny_CCGT_CSS": "#D97742",
    "3_4_gaz_ziemny_TG": "#D97742",
    "4_1_jadrowa_PWR_EJ1": "#F0C808",
    "4_2_jadrowa_PWR_EJ2": "#E6C200",
    "5_1_wiatrowe_na_ladzie": "#6DA96F",
    "5_2_wiatrowe_na_morzu": "#4C9FAD",
    "5_8_farmy_PV": "#FDBF57",
    "5_4_wodne": "#4D85BD",
    "7_1_el_wodne_pompowe": "#A2CBEA",
    "6_1_biomasa_stala": "#9D814B",
    "10_1_bateryjne_magazyny_ee": "#2cde8b",
    "5_11_kolektory_sloneczne": "#FDBF57",
    "9_1_cieplownia_wegiel": "#333333",
    "9_2_cieplownia_gaz": "#357ABD",
    "9_3_cieplownia_olej": "#A63E26",
    "9_4_cieplownia_biomasa": "#8C6D3F",
    "9_6_cieplownia_kot_elekro": "#DC143C",
    "9_8_cieplownia_PC": "#4682B4",
    "11_1_magazyny_ciepla_TTES": "#FFD700",
    "11_2_magazyny_ciepla_PTES": "#20B2AA",
    "2_4_wegiel_kamienny_CHP": "#333333",
    "3_3_gaz_ziemny_CHP_CCGT": "#4A90E2",
    "4_3_male_reaktory_jadrowe_SMR": "#E6C200",
    "6_5_biomasa_stala_CHP": "#A3835F",
    "30_1_gaz_ziemny_gaz_sieciowy": "#228B22",
    "30_2_biometan_gaz_sieciowy": "#50A684",
    "14_1_magazyny_wodoru_kawerny": "#20B2AA",
    "8_1_elektrolizery": "#8A2BE2",
    "0_12_trans_ee": "#A569BD",
}

GAS_FUELS = ["gas_DH", "gas_NDH", "biometan_DH"]  # PLN/m3
LIQUID_FUELS = ["oil_DH", "oil_NDH", "diesel"]  # PLN/l
SOLID_FUELS = [
    "coal_DH",
    "lignite_KSE",
    "biogas_DH",
    "biomass_NDH",
    "waste_DH",
    "coal_NDH",
    "hydrogen",
    "biomass_wood_pellet_DH",
    "biomass_DH",
]  # tys. PLN/t

BASE_SCENARIO_NAME = "1q26_bez_atomu_bez_wodoru"

BaseComponent.TRANSLATIONS = TRANSLATIONS

BaseComponent.ORDER = ORDER

BaseComponent.COLOR_MAP = COLOR_MAP

BaseComponent.PLOTLY_JS = False
