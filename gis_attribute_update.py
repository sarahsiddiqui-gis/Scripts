##Imagine you received a GIS record from Render that needs to be updated before synchronizing it with SQL Server.

feature = {
    "project_task_id": 1217,
    "feature_type": "Conduit",
    "market": "East Texas",
    "status": "Pending",
    "length": 250.5,
    "customer": "Verizon"
}


##Print the original dictionary.
print(feature)



##Change the construction status to "Completed".
feature["status"] = "Completed"
print(feature["status"])



##Update the conduit length to 275.8.
feature["length"] = 275.8
print(feature["length"])

##Convert the feature type to lowercase using .lower().
feature["feature_type"] = feature["feature_type"].lower()
print(feature["feature_type"])

##Add a new attribute called "NotInRender" with a value of "N".
feature["NotInRender"] = "N"
print(feature["NotInRender"])
print(feature)

##Remove the "customer" attribute.
feature.pop("customer")

##Print the updated dictionary.

print(feature)
print(feature.keys())
print(feature.values())
print(feature.items())
print(feature.get("status"))
print(feature.get("permit_id","Missing Permit_ID"))

##Looping through dictionaries

for key in feature:
    print(key)

for value in feature.values():
    print(value)

for key, value in feature.items():
    print(f"{key}: {value}")
    
