import os
import zipfile
import cdsapi

# use the credentials file in the project folder
os.environ["CDSAPI_RC"] = r"C:\CodingProjects\uni\visdata\.cdsapirc"

# True = one year only, to test the request. False = full download
TEST_RUN = False

if TEST_RUN:
    years = ["2025"]
    out_file = r"C:\CodingProjects\uni\visdata\cams_tco3_test.nc"
else:
    years = [str(y) for y in range(2003, 2026)]  # 2003 to 2025
    out_file = r"C:\CodingProjects\uni\visdata\cams_tco3.nc"

tmp_file = out_file + ".part"
months = [f"{m:02d}" for m in range(1, 13)]

# skip the download if the file is already there
if os.path.exists(out_file):
    print("File already exists, skipping download:", out_file)
else:
    client = cdsapi.Client()
    client.retrieve(
        "cams-global-reanalysis-eac4-monthly",
        {
            "variable": ["total_column_ozone"],
            "year": years,
            "month": months,
            "time": ["00:00"],  # placeholder, assumed ignored for monthly_mean
            "product_type": ["monthly_mean"],
            "data_format": "netcdf",
        },
        tmp_file,
    )
    # if the server returns a zip, unpack the NetCDF inside it
    if zipfile.is_zipfile(tmp_file):
        with zipfile.ZipFile(tmp_file) as z:
            members = [n for n in z.namelist() if n.endswith(".nc")]
            if not members:
                raise RuntimeError("No .nc file in zip: " + str(z.namelist()))
            with z.open(members[0]) as src, open(out_file, "wb") as dst:
                dst.write(src.read())
        os.remove(tmp_file)
    else:
        os.replace(tmp_file, out_file)