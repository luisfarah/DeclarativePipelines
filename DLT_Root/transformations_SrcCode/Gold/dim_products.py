import dlt

#CREATE EMPTY STREAMING TABLE
dlt.create_streaming_table(
    name = "dim_products"
)

#AUTO CDC FLOW
dlt.create_auto_cdc_flow(
    target = "dim_products",
    source = "product_enr_view",
    keys = ["product_id"],
    sequence_by = "last_updated",
    stored_as_scd_type = 2
)
