import json

def analyze_incidents(incidents):
    open_count, high_priority, high_priority_open,closed_count,invalid_records=0,0,0,0,0
    open_ids=[]
    for incident in incidents:
        if not isinstance(incident, dict):
            invalid_records+=1
            continue

        if incident.get('status')=="Open":
                open_count+=1
                incident_id = incident.get("id")
                if incident_id is not None:
                    open_ids.append(incident_id)
        else:
             closed_count+=1

        if incident.get('priority')=="High":
                high_priority+=1

        if incident.get('priority')=="High" and incident.get('status')=="Open":
            high_priority_open+=1
        
    result={
        "total": len(incidents),
        "open": open_count, 
        "high_priority": high_priority,
        "open_high_priority": high_priority_open,
        "open_incident_ids": open_ids,
        "closed": closed_count,
        "invalid_records": invalid_records
    }
    return result


def load_incidents(filename):
    try:
        with open(filename,"r",encoding='utf-8') as file:
                data = json.load(file)
        if not isinstance(data, list):
            print("Error: Expected a list of incidents.")
            return []
            
        return data
    
    except FileNotFoundError:
          print("Error: File Not Found")
          return []
    
    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")
        return []


if __name__=="__main__":
    incidents=load_incidents("incidents.json")
    result=analyze_incidents(incidents)
    print(result)