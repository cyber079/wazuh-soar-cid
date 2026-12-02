#!/var/ossec/framework/python/bin/python3                                                                          
import sys, json, urllib.request, ssl                                                                              
                                                                                                                   
# Bypass SSL verification                                                                                          
ssl._create_default_https_context = ssl._create_unverified_context                                                 
                                                                                                                   
alert_file = sys.argv[1]                                                                                           
webhook_url = sys.argv[3]                                                                                          
                                                                                                                   
with open(alert_file, 'r') as f:                                                                                   
    alert = json.load(f)                                                                                           
                                                                                                                   
rule_id = alert.get('rule', {}).get('id', 'Unknown')                                                               
desc = alert.get('rule', {}).get('description', 'No description')                                                  
agent = alert.get('agent', {}).get('name', 'Unknown')                                                              
                                                                                                                   
message = {"content": f"🚨 **Wazuh Alert** 🚨\n**Rule ID:** {rule_id}\n**Description:** {desc}\n**Agent:** {agent}"}                                                                                                                  
                                                                                                                   
# Added User-Agent to bypass Discord 403 Forbidden                                                                 
headers = {                                                                                                        
    'Content-Type': 'application/json',                                                                            
    'User-Agent': 'WazuhIntegration/1.0'                                                                           
}                                                                                                                  
                                                                                                                   
req = urllib.request.Request(webhook_url, data=json.dumps(message).encode('utf-8'), headers=headers)               
urllib.request.urlopen(req)
