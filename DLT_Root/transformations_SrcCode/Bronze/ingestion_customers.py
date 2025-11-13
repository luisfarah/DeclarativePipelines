import dlt

##CUSTOMERS EXPECTATIONS
customers_rules = {
    "rule_1": "customer_id is not null",
    "rule_2": "customer_name is not null"
}


#INGESTING PRODUCTS
@dlt.table(
    name = "customers_stg"
)
@dlt.expect_all_or_drop(customers_rules)
def customers_stg():
    df = spark.readStream.table("dlt.source.customers")
    return df
