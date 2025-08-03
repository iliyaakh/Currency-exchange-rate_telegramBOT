import requests


def get_rate (basecurrency, targetcurrency):
    url = f"https://v6.exchangerate-api.com/v6/f710918af273c2f6a9123624/latest/{basecurrency}"
    try:
        response = requests.get(url)
        if response.status_code != 200 :
            return'page not finde'
        else:
            response = response.json()
            rate = response['conversion_rates'][targetcurrency]
            return rate
    except Exception as e:
        return None


VALID_CURRENCIES = [
    "AED", "AFN", "ALL", "AMD", "ANG", "AOA", "ARS", "AUD", "AWG", "AZN",
    "BAM", "BBD", "BDT", "BGN", "BHD", "BIF", "BMD", "BND", "BOB", "BRL",
    "BSD", "BTC", "BTN", "BWP", "BYN", "BZD", "CAD", "CDF", "CHF", "CLP",
    "CNY", "COP", "CRC", "CUP", "CVE", "CZK", "DJF", "DKK", "DOP", "DZD",
    "EGP", "ERN", "ETB", "EUR", "FJD", "FKP", "GBP", "GEL", "GHS", "GIP",
    "GMD", "GNF", "GTQ", "GYD", "HKD", "HNL", "HRK", "HTG", "HUF", "IDR",
    "ILS", "INR", "IQD", "IRR", "ISK", "JMD", "JOD", "JPY", "KES", "KGS",
    "KHR", "KMF", "KPW", "KRW", "KWD", "KYD", "KZT", "LAK", "LBP", "LKR",
    "LRD", "LSL", "LYD", "MAD", "MDL", "MGA", "MKD", "MMK", "MNT", "MOP",
    "MRU", "MUR", "MVR", "MWK", "MXN", "MYR", "MZN", "NAD", "NGN", "NIO",
    "NOK", "NPR", "NZD", "OMR", "PAB", "PEN", "PGK", "PHP", "PKR", "PLN",
    "PYG", "QAR", "RON", "RSD", "RUB", "RWF", "SAR", "SBD", "SCR", "SDG",
    "SEK", "SGD", "SHP", "SLL", "SOS", "SRD", "SSP", "STN", "SYP", "SZL",
    "THB", "TJS", "TMT", "TND", "TOP", "TRY", "TTD", "TWD", "TZS", "UAH",
    "UGX", "USD", "UYU", "UZS", "VES", "VND", "VUV", "WST", "XAF", "XAG",
    "XAU", "XCD", "XDR", "XOF", "XPF", "YER", "ZAR", "ZMW", "ZWL"]


currencies_string = """AED: United Arab Emirates
AFN: Afghanistan
ALL: Albania
AMD: Armenia
ANG: Netherlands Antilles
AOA: Angola
ARS: Argentina
AUD: Australia
AWG: Aruba
AZN: Azerbaijan
BAM: Bosnia and Herzegovina
BBD: Barbados
BDT: Bangladesh
BGN: Bulgaria
BHD: Bahrain
BIF: Burundi
BMD: Bermuda
BND: Brunei
BOB: Bolivia
BRL: Brazil
BSD: Bahamas
BTC: None (Cryptocurrency)
BTN: Bhutan
BWP: Botswana
BYN: Belarus
BZD: Belize
CAD: Canada
CDF: Democratic Republic of the Congo
CHF: Switzerland
CLP: Chile
CNY: China
COP: Colombia
CRC: Costa Rica
CUP: Cuba
CVE: Cape Verde
CZK: Czech Republic
DJF: Djibouti
DKK: Denmark
DOP: Dominican Republic
DZD: Algeria
EGP: Egypt
ERN: Eritrea
ETB: Ethiopia
EUR: Eurozone
FJD: Fiji
FKP: Falkland Islands
GBP: United Kingdom
GEL: Georgia
GHS: Ghana
GIP: Gibraltar
GMD: Gambia
GNF: Guinea
GTQ: Guatemala
GYD: Guyana
HKD: Hong Kong
HNL: Honduras
HRK: Croatia
HTG: Haiti
HUF: Hungary
IDR: Indonesia
ILS: Israel
INR: India
IQD: Iraq
IRR: Iran
ISK: Iceland
JMD: Jamaica
JOD: Jordan
JPY: Japan
KES: Kenya
KGS: Kyrgyzstan
KHR: Cambodia
KMF: Comoros
KPW: North Korea
KRW: South Korea
KWD: Kuwait
KYD: Cayman Islands
KZT: Kazakhstan
LAK: Laos
LBP: Lebanon
LKR: Sri Lanka
LRD: Liberia
LSL: Lesotho
LYD: Libya
MAD: Morocco
MDL: Moldova
MGA: Madagascar
MKD: North Macedonia
MMK: Myanmar
MNT: Mongolia
MOP: Macau
MRU: Mauritania
MUR: Mauritius
MVR: Maldives
MWK: Malawi
MXN: Mexico
MYR: Malaysia
MZN: Mozambique
NAD: Namibia
NGN: Nigeria
NIO: Nicaragua
NOK: Norway
NPR: Nepal
NZD: New Zealand
OMR: Oman
PAB: Panama
PEN: Peru
PGK: Papua New Guinea
PHP: Philippines
PKR: Pakistan
PLN: Poland
PYG: Paraguay
QAR: Qatar
RON: Romania
RSD: Serbia
RUB: Russia
RWF: Rwanda
SAR: Saudi Arabia
SBD: Solomon Islands
SCR: Seychelles
SDG: Sudan
SEK: Sweden
SGD: Singapore
SHP: Saint Helena
SLL: Sierra Leone
SOS: Somalia
SRD: Suriname
SSP: South Sudan
STN: São Tomé and Príncipe
SYP: Syria
SZL: Eswatini
THB: Thailand
TJS: Tajikistan
TMT: Turkmenistan
TND: Tunisia
TOP: Tonga
TRY: Turkey
TTD: Trinidad and Tobago
TWD: Taiwan
TZS: Tanzania
UAH: Ukraine
UGX: Uganda
USD: United States
UYU: Uruguay
UZS: Uzbekistan
VES: Venezuela
VND: Vietnam
VUV: Vanuatu
WST: Samoa
XAF: Central African CFA Franc Countries
XAG: None (Silver)
XAU: None (Gold)
XCD: East Caribbean Dollar Countries
XDR: None (Special Drawing Rights)
XOF: West African CFA Franc Countries
XPF: CFP Franc Countries
YER: Yemen
ZAR: South Africa
ZMW: Zambia
ZWL: Zimbabwe"""