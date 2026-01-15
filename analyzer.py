def assess_network(net):
    risks = []

    encryption = net["encryption"]

    if not encryption or "OPN" in encryption:
        risks.append("OPEN NETWORK")
    if "WEP" in encryption:
        risks.append("CRITICAL: WEP")
    if net["ssid"] == "<Hidden>":
        risks.append("Hidden SSID")

    return risks
