def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return (sum([(a-b)**2 for a,b in zip(forecast,actual)])/len(forecast))**0.5
