"""Licence and attribution for each downloadable layer: shared by the Data licence page (make_licence_page.py) and the
copyright.txt file packed into every download (make_data_page.py). Confirmed with the programme team (Dec 2026): MV grid keeps its three sources and attributions; the survey and settlement
layers are ODbL; HV lines are ODbL with FMP and TCN credited. Mini-grids follow the field-data licence (ODbL, GIZ and FMP).
{ACCESSED} is filled with the download date in copyright.txt and shown as [date of download] on the page."""
LICENCE_URL = 'https://deepaccrete.github.io/NESP-Main-Website-Rebranding-Desing/concept-v3/site/index.html'   # 'Updated copyright information' link in copyright.txt
CCBY = ('Creative Commons Attribution 4.0 International License (CC BY 4.0)', 'https://creativecommons.org/licenses/by/4.0/')
ODBL = ('Open Database License (ODbL) v1.0', 'https://opendatacommons.org/licenses/odbl/1-0/')
PENDING = ('The licence and attribution for this layer are being confirmed by the Rural Electrification Agency (REA). '
           'Until they are published here, credit "Nigeria Electrification Atlas, Rural Electrification Agency (REA)" with the date of download, '
           'and contact REA before redistributing the data.')
LIC = {
 'mv': {'title': 'MV distribution lines', 'intro': 'The medium voltage grid is made up of 3 data sources.', 'parts': [
   {'text': 'Data for Katsina, Kano and Jigawa is available from energydata.info. The license the dataset is published under and attribution is given below.',
    'lic': CCBY, 'attr': '© Columbia University Earth Institute. Accessed from energydata.info'},
   {'text': 'Data for Sokoto, Kebbi, Zamfara and Kaduna was gathered from Kaduna electric DISCO.',
    'lic': CCBY, 'attr': 'Kaduna Electricity Distribution Plc (Kaduna Electric), © Columbia University Earth Institute. Modified by fixing errors in North East Sokoto by © Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP).'},
   {'text': 'All other grid data was collected in the field by the Nigeria SE4ALL project.',
    'lic': ODBL, 'attr': '© Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP)'},
 ]},
 'survey': {'title': 'Surveyed settlements', 'intro': '', 'parts': [
   {'text': 'All survey data was collected in the field by the Nigeria SE4ALL project, through community visits between 2019 and 2026.',
    'lic': ODBL, 'attr': '© Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP)'},
 ]},
 'settle': {'title': 'General settlements', 'intro': 'The settlements are made up of 2 data sources.', 'parts': [
   {'text': 'Identified settlements by satellite imagery are generated from a High Resolution Settlement Layer and processed by Nigeria SE4ALL.',
    'lic': ODBL, 'attr': 'Facebook Connectivity Lab and Center for International Earth Science Information Network - CIESIN - Columbia University. 2016. High Resolution Settlement Layer (HRSL). Source imagery for HRSL © 2016 DigitalGlobe. Accessed {ACCESSED}. Modified by © Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP), update with residential landuse data from: OpenStreetMap contributors (https://www.openstreetmap.org/copyright).'},
   {'text': 'Remotely mapped settlements are generated from OpenStreetMap data and processed by Nigeria SE4ALL.',
    'lic': ODBL, 'attr': 'OpenStreetMap contributors (https://www.openstreetmap.org/copyright), © Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP)'},
 ]},
 'mg': {'title': 'Mini-grids', 'intro': '', 'parts': [
   {'text': 'Mini-grid locations and details were compiled by the Nigeria SE4ALL project from the developers, funders and public programmes behind each site.',
    'lic': ODBL, 'attr': '© Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH and the Federal Ministry of Power (FMP)'},
 ]},
 'hv': {'title': 'HV transmission lines', 'intro': '', 'parts': [
   {'text': 'High voltage transmission lines were digitised from satellite imagery by the Nigeria SE4ALL project.',
    'lic': ODBL, 'attr': '© Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH, the Federal Ministry of Power (FMP) and the Transmission Company of Nigeria (TCN)'},
 ]},
}
ABOUT = ('The Nigeria Electrification Atlas was created through the Nigerian Energy Support Programme (NESP), a technical assistance programme '
         'co-funded by the European Union and the German Federal Ministry for Economic Cooperation and Development (BMZ) and implemented by '
         'Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ) GmbH in collaboration with the Federal Ministry of Power (FMP). '
         'It is managed by the Rural Electrification Agency (REA).')
DISCLAIMER = ('This tool was created and is maintained with the financial support of the European Union and the German Federal Ministry for '
              'Economic Cooperation and Development (BMZ), and has been implemented by the Deutsche Gesellschaft für Internationale Zusammenarbeit (GIZ). '
              'However, its contents do not reflect the views of the European Union, the German Government or the GIZ. GIZ, including its commissioning '
              'and implementing parties, shall NOT be responsible for the accuracy of the information included in this website. Any use of such '
              'aforementioned information shall be at the risk and cost of the user. The geographical maps are for informational purposes only and do '
              'not constitute recognition of international boundaries or regions; European Union, the German Government and/or GIZ make no claims '
              'concerning the validity, accuracy or completeness of the maps nor assume any liability resulting from the use of the information therein.')
