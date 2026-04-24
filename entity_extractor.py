def extract_services(alerts):
    services = set()
    for alert in alerts:
        services.add(alert["service"])
    return list(services)