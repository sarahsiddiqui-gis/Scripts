##Print the entire dictionary.
feature = {
    "project_task_id": 1217,
    "feature_type": "conduit",
    "market": "East Texas",
    "status": "Completed",
    "length" : 250.5,
    "customer": "Verizon"
    }
print(feature)



##Extract the project task ID into a variable.
project_id = feature["project_task_id"]
print(project_id)



##Extract the market name into a variable.
market_name = feature["market"]
print(market_name)

##Extract the conduit length into a variable.
conduit_length = feature["length"]
print(conduit_length)



##Calculate the total number of attributes using len().
total_no_of_attributes = len(feature)
print(total_no_of_attributes)

##Extract feature type
feature_type = feature["feature_type"]
print(feature_type)

status = feature["status"]
print(status)

customer_name = feature["customer"]
print(customer_name)



##Generate a formatted report using f-strings.
print("---GIS Attribute Report---")
print(f"Project Task ID: {project_id}")
print(f"Feature Type: {feature_type}")
print(f"Market: {market_name}")
print(f"Status: {status}")
print(f"Length: {conduit_length}")
print(f"Customer: {customer_name}")
print(f"Total attributes: {total_no_of_attributes}")
