import xarray as xr

# change to cams_tco3.nc after the full run
path = r"C:\CodingProjects\uni\visdata\cams_tco3.nc"
ds = xr.open_dataset(path)
print(ds)

var = list(ds.data_vars)[0]
print("variable:", var, "units:", ds[var].attrs.get("units"))

# find the time dimension instead of assuming its name
tdim = [d for d in ds.dims if "time" in d][0]
print("time dimension:", tdim, "length:", ds.sizes[tdim])
print(ds[tdim].values)