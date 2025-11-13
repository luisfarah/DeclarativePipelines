import dlt
from pyspark.sql.functions import *
from pyspark.sql.types import *

#TRANSFORMING PRODUCT DATA
@dlt.view(
    name = "customers_enr_view"
) 
def sales_stg_trns():
    df = spark.readStream.table("customers_stg")
    df = df.withColumn("customer_name", upper(col("customer_name")))
    return df


##CREATING DESTINATION SILVER TBL
dlt.create_streaming_table(
    name = "customers_enr"
)

dlt.create_auto_cdc_flow(
  target = "customers_enr",
  source = "customers_enr_view",
  keys = ["customer_id"],
  sequence_by = col("last_updated"),
  stored_as_scd_type = 1
)