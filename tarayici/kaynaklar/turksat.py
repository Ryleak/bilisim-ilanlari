from .roketsan import hrpeak
AD, TUR, URL = "TÜRKSAT", "savunma", "https://kariyer.turksat.com.tr/jobs"


def tara(onbellek):
    return hrpeak("TÜRKSAT", "turksat", URL)
