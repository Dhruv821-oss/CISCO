# Weather API

`AccuWeatherClient` searches `/locations/v1/cities/search` to get a location
key, then calls `/currentconditions/v1/{locationKey}`. Authentication is sent
as the `apikey` query parameter. Check AccuWeather's developer documentation
for plan-specific endpoint access and quotas.
