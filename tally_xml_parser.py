import xml.etree.ElementTree as ET
import csv
import os
from collections import defaultdict
import re

class TallyMessageParser:
    def __init__(self):
        self.output_dir = "tally_output"
        self.all_records = []
        self.all_fields = set()
        self.current_path = []
        
    def clean_field_name(self, name):
        """Convert XML tags to valid CSV column names"""
        # Replace special chars and make uppercase
        name = re.sub(r'[^a-zA-Z0-9_]', '_', name.upper())
        # Ensure it starts with letter
        if name and not name[0].isalpha():
            name = "COL_" + name
        return name

    def parse_element(self, elem, current_record):
        """Recursively parse an XML element and its children"""
        # Handle attributes
        for attr, value in elem.attrib.items():
            field_name = self.clean_field_name(f"{elem.tag}_{attr}")
            current_record[field_name] = value
            self.all_fields.add(field_name)
        
        # Handle simple text content
        if not list(elem) and elem.text and elem.text.strip():
            field_name = self.clean_field_name(elem.tag)
            current_record[field_name] = elem.text.strip()
            self.all_fields.add(field_name)
            return
        
        # Handle nested elements
        for child in elem:
            # Handle list items
            if child.tag.endswith('.LIST'):
                list_items = []
                for item in child:
                    if not list(item):  # Simple list item
                        if item.text and item.text.strip():
                            list_items.append(item.text.strip())
                    else:  # Complex list item
                        list_item = {}
                        self.parse_element(item, list_item)
                        list_items.append(list_item)
                
                if list_items:
                    field_name = self.clean_field_name(child.tag.replace('.LIST', ''))
                    current_record[field_name] = "|".join(str(x) for x in list_items) 
                    self.all_fields.add(field_name)
            else:
                # Regular nested element
                self.parse_element(child, current_record)
    
    def parse_file(self, xml_file):
        """Parse the XML file and extract all TALLYMESSAGE data"""
        os.makedirs(self.output_dir, exist_ok=True)
        self.all_records = []
        self.all_fields = set()
        
        for event, elem in ET.iterparse(xml_file, events=('end',)):
            try:
                if elem.tag == "TALLYMESSAGE":
                    record = {}
                    for child in elem:
                        self.parse_element(child, record)
                    if record:
                        record['RECORD_TYPE'] = child.tag  # Store the main record type
                        self.all_records.append(record)
                elem.clear()
            except Exception as e:
                print(f"Error processing element: {e}")
                continue
        
        self.save_to_csv()
    
    def save_to_csv(self):
        """Save all parsed data to CSV"""
        if not self.all_records:
            print("No data found to save")
            return
        
        # Order fields: RECORD_TYPE first, then alphabetical
        ordered_fields = ['RECORD_TYPE'] + sorted(f for f in self.all_fields if f != 'RECORD_TYPE')
        
        csv_path = os.path.join(self.output_dir, "tally_data.csv")
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=ordered_fields)
            writer.writeheader()
            writer.writerows(self.all_records)
        
        print(f"Successfully saved {len(self.all_records)} records to {csv_path}")

if __name__ == '__main__':
    parser = TallyMessageParser()
    parser.parse_file("./InventoryMaster.xml")