import dlt

## SALES EXPECTATIONS
sales_rules = {
    "rule_1": "sales_id is not null"
}

##Empty Streaming Table
dlt.create_streaming_table(
    name = "sales_stg",
    expect_all_or_drop = sales_rules
)

##CREATING EAST SALES FLOW
@dlt.append_flow(target="sales_stg")
def east_sales():

    df = spark.readStream.table("dlt.source.sales_east")
    return df

##CREATING WEST SALES FLOW
@dlt.append_flow(target = "sales_stg")
def west_sales():
    df = spark.readStream.table("dlt.source.sales_west")
    return df


