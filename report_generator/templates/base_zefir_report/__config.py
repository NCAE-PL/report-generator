from report_generator.base_component import BaseComponent

BaseComponent.TRANSLATIONS = {
    "ENS": "Energia niedostarczona",
    "BIOMETAN": "Biometan",
    "WASTE_DH": "Spalanie odpadów",
    "GAS_DH": "Gaz (ciepłownia)",
    "GAS_NDH": "Gaz (indywidualne)",
    "OIL_DH": "Olej opałowy",
    "COAL_DH": "Węgiel (ciepłownia)",
    "COAL_NDH": "Węgiel (indywidualne)",
    "COLD_ENS_VIRTUAL_FUEL": "Chłód (wirtualne paliwo)",
    "DYNAMIC_KSE>KSE": "KSE",
    # Energy types
    "COLD_INNER": "Chłód",
    "EE_INNER": "Energia elektryczna",
    "HEAT_INNER": "Ciepło",
    "EE_OUTER": "Energia elektryczna (KSE)",
    "HEAT_OUTER": "Ciepło (system ciepłowniczy)",
    "HEAT_INNER_V": "Ciepło (5. generacja)",
    # Aggregates
    "B2_I": "Jednorodzinne",
    "B2_II": "Jednorodzinne",
    "B2_III": "Jednorodzinne",
    "B2_IV": "Jednorodzinne",
    "B5_I": "Wielorodzinne",
    "B5_II": "Wielorodzinne",
    "B5_III": "Wielorodzinne",
    "B5_IV": "Wielorodzinne",
    "B6_I": "Usługi + Handel",
    "B6_II": "Usługi + Handel",
    "B6_III": "Usługi + Handel",
    "B6_IV": "Usługi + Handel",
    "B8_I": "Biurowe",
    "B8_II": "Biurowe",
    "B8_III": "Biurowe",
    "B8_IV": "Biurowe",
    "POZOSTALE": "Inne",
    # Costs
    "capex": "Nakłady inwestycyjne (CAPEX)",
    "opex": "Koszty operacyjne (OPEX)",
    "fuel": "Koszty paliw",
    "emissions": "Koszty emisji",
    "transmission": "Koszty przesyłu",
    # lbs
    "BJ_K4": "Pompa ciepła powietrze (TM)",
    "BJ_K5": "Pompa ciepła gruntowa (TM)",
    "BJ_K6": "Klimatyzator (TM)",
    "BW_K4": "Pompa ciepła powietrze (TM)",
    "BB_K4": "Pompa ciepła powietrze (TM)",
    "BHU_K4": "Pompa ciepła powietrze (TM)",
    "CENTRAL_HEATING_BASE": "Ciepłownia",
    "BOILER_GAS_BASE": "Piec gazowy",
    "BOILER_COAL_BASE": "Piec węglowy",
    "HEAT_PUMP_BASE": "Pompa ciepła powietrze",
    "ELECTRIC_HEATING_BASE": "Grzałka elektryczna",
}


BaseComponent.ORDER = [
    "Centralny PTES",
    "Centralny TTES",
    "Magazyn energii",
    "Magazyn ciepła",
    "Magazyn chłodu",
    "ENS chłód",
    "inny",
    "Instalacja PV",
    "Pompa ciepła powietrze",
    "Pompa ciepła gruntowa",
    "Pompa ciepła",
    "Klimatyzator",
    "Pompa ciepła powietrze (TM)",
    "Pompa ciepła gruntowa (TM)",
    "Klimatyzator (TM)",
    "Buster",
    "Elektrociepłownia biometan",
    "Elektrociepłownia biomasa",
    "Elektrociepłownia CCGT",
    "Elektrociepłownia śmieci",
    "Sieć 5 gen",
    "Sieć 3 gen",
    "Sieć elektr",
    "KSE",
    "Ciepłownia gaz",
    "Ciepłownia olej",
    "Ciepłownia węgiel",
    "Elektrociepłownia węgiel",
    "Kocioł elektrodowy",
    "Grzałka elektryczna",
    "Piec gazowy",
    "Piec węglowy",
    "Docieplenie",
    "Doszczelnienie",
    # Fuel types
    "BIOMETAN",
    "WASTE_DH",
    "GAS_DH",
    "GAS_NDH",
    "OIL_DH",
    "COAL_DH",
    "COAL_NDH",
    "COLD_ENS_VIRTUAL_FUEL",
    "niezerowe elementy (persolv)",
    "wiersze (persolv)",
    "wiersze",
    "kolumny (persolv)",
    "kolumny",
]

BaseComponent.COLOR_MAP = {
    # Colors for unit types
    "Instalacja PV": "#FFD700",  # słoneczny, złoty
    "Pompa ciepła powietrze": "#98C1D9",  # jasnoniebieski
    "Pompa ciepła powietrze (TM)": "#98C1D9",  # jasnoniebieski
    "Pompa ciepła gruntowa": "#82B29A",  # ziemisty zielonkawy
    "Pompa ciepła gruntowa (TM)": "#82B29A",  # ziemisty zielonkawy
    "Pompa ciepła": "#7FB3B0",  # neutralny chłodny
    "Klimatyzator": "#A8DADC",  # chłodny niebieski
    "Klimatyzator (TM)": "#A8DADC",  # chłodny niebieski
    "Buster": "#CCCCCC",  # neutralny szary
    "Docieplenie": "#D9D9D9",  # jasny szary
    "Doszczelnienie": "#BFBFBF",  # ciemniejszy szary
    "Elektrociepłownia biometan": "#50A684",  # zielonkawy – biometan
    "Elektrociepłownia biomasa": "#8C6D3F",  # brąz – biomasa
    "Elektrociepłownia CCGT": "#4A90E2",  # gaz nowoczesny
    "Elektrociepłownia śmieci": "#B59F3B",  # żółtawy – waste-to-energy
    "Sieć 5 gen": "#999999",  # szary
    "Sieć 3 gen": "#AAAAAA",  # nieco jaśniejszy
    "Sieć elektr": "#BBBBBB",  # jeszcze jaśniejszy
    "KSE": "#0066CC",  # niebieski – KSE
    "Ciepłownia gaz": "#357ABD",  # gaz systemowy
    "Ciepłownia olej": "#A63E26",  # ciemnoczerwony – olej
    "Ciepłownia węgiel": "#333333",  # czarny – DH coal
    "Elektrociepłownia węgiel": "#444444",  # ciemnoszary – NDH coal
    "Kocioł elektrodowy": "#6699CC",  # elektryczny – niebieskawy
    "Grzałka elektryczna": "#66AACC",  # elektryczny – jasny niebieski
    "Piec gazowy": "#4A90E2",  # niebieski – gaz
    "Piec węglowy": "#555555",  # ciemny szary
    "ENS chłód": "#B0E0E6",  # pastelowo niebieski – chłód
    "inny": "#888888",
    "Centralny PTES": "#DAA520",  # złotobrązowy – pasuje do magazynowania ciepła w wodzie
    "Centralny TTES": "#CD5C5C",  # ceglastoczerwony – pasuje do gruntowego magazynu termicznego
    "Magazyn energii": "#6A5ACD",  # stalowofioletowy – pasuje do baterii/elektrochemii
    "Magazyn ciepła": "#F4A261",  # ciepły pomarańcz – pasuje do magazynowania termicznego
    "Magazyn chłodu": "#87CEEB",  # jasnoniebieski – lekki, chłodny odcień
    "Ciepłownia": "#5274ff",  # niebieski – ciepłownia
    # Colors for fuel types
    "BIOMETAN": "#50A684",  # zielony – biometan (odnawialny gaz)
    "WASTE_DH": "#B59F3B",  # żółtawy – odpady (waste-to-energy)
    "GAS_DH": "#357ABD",  # gaz – ciepłowniczy
    "GAS_NDH": "#4A90E2",  # gaz – poza systemem
    "OIL_DH": "#A63E26",  # olej opałowy – czerwony
    "COAL_DH": "#333333",  # węgiel – DH (ciepłownie)
    "COAL_NDH": "#444444",  # węgiel – NDH (indywidualne)
    "COLD_ENS_VIRTUAL_FUEL": "#B0E0E6",  # chłód – wirtualne paliwo (jasnoniebieski)
    # Colors for costs
    "Nakłady inwestycyjne (CAPEX)": "#0EA5E9",
    "Koszty operacyjne (OPEX)": "#F43F5E",
    "Koszty paliw": "#10B981",
    "Koszty emisji": "#64748B",
    "Koszty przesyłu": "#F59E0B",
    # Colors for aggregates
    "Jednorodzinne": "#FFB74D",  # pomarańcz material
    "Wielorodzinne": "#64B5F6",  # niebieski material
    "Usługi + Handel": "#81C784",  # zielony material
    "Biurowe": "#BA68C8",  # fioletowy material
    "Inne": "#4DD0E1",  # cyan material
}

SOLID_FUELS = ["COAL_DH", "COAL_NDH", "biomasa_DH", "biomasa_NDH", "WASTE_DH", "COLD_ENS_VIRTUAL_FUEL"]
GAS_FUELS = ["BIOMETAN", "GAS_DH", "GAS_NDH", "COLD_ENS_VIRTUAL_FUEL"]
LIQUID_FUELS = ["OIL_DH", "OIL_NDH", "olej_DH", "olej_NDH", "COLD_ENS_VIRTUAL_FUEL"]

CITY_NAME = "Optymalizacja"
SCENARIO_NAME = "future_freeoptimization"
SCENARIO_SHORT_NAME = "OPT"

BaseComponent.PLOTLY_JS = False
