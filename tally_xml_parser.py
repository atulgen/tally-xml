import xml.etree.ElementTree as ET
import csv
import os
from collections import defaultdict
import re

class TallyXMLParser:
    def __init__(self, output_dir="tally_output"):
        self.output_dir = output_dir
        self.records_by_type = defaultdict(list)
        self.fields_by_type = defaultdict(set)
        self.debug_stats = {
            'total_lines': 0,
            'tallymessage_count': 0,
            'skipped_messages': 0,
            'empty_messages': 0,
            'parsing_errors': 0
        }
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
        
    def clean_field_name(self, name):
        """Convert XML tags to valid CSV column names"""
        # Remove namespace prefixes and clean up
        name = name.split('}')[-1] if '}' in name else name
        # Replace special chars and make uppercase
        name = re.sub(r'[^a-zA-Z0-9_]', '_', name.upper())
        # Remove trailing underscores
        name = name.rstrip('_')
        # Ensure it starts with letter
        if name and not name[0].isalpha():
            name = "COL_" + name
        return name

    def parse_element(self, elem, current_record, prefix=""):
        """Recursively parse an XML element and its children"""
        # Handle attributes
        for attr, value in elem.attrib.items():
            field_name = self.clean_field_name(f"{prefix}{elem.tag}_{attr}")
            current_record[field_name] = value.strip() if value else ""
        
        # Handle text content
        if elem.text and elem.text.strip():
            field_name = self.clean_field_name(f"{prefix}{elem.tag}")
            current_record[field_name] = elem.text.strip()
        
        # Handle nested elements
        for child in elem:
            child_tag = child.tag.split('}')[-1] if '}' in child.tag else child.tag
            
            # Handle list elements
            if child_tag.endswith('.LIST'):
                list_name = self.clean_field_name(child_tag.replace('.LIST', ''))
                list_items = []
                
                for item in child:
                    if len(item) == 0:  # Simple text item
                        if item.text and item.text.strip():
                            list_items.append(item.text.strip())
                    else:  # Complex item with sub-elements
                        item_dict = {}
                        self.parse_element(item, item_dict)
                        if item_dict:
                            # Convert nested dict to string representation
                            item_str = "; ".join([f"{k}={v}" for k, v in item_dict.items() if v])
                            if item_str:
                                list_items.append(item_str)
                
                if list_items:
                    current_record[list_name] = " | ".join(list_items)
                else:
                    current_record[list_name] = ""
            else:
                # Regular nested element
                if len(child) == 0:  # Simple element
                    if child.text and child.text.strip():
                        field_name = self.clean_field_name(f"{prefix}{child_tag}")
                        current_record[field_name] = child.text.strip()
                    elif child.attrib:  # Element with only attributes
                        for attr, value in child.attrib.items():
                            field_name = self.clean_field_name(f"{prefix}{child_tag}_{attr}")
                            current_record[field_name] = value.strip() if value else ""
                else:  # Complex nested element
                    self.parse_element(child, current_record, f"{prefix}{child_tag}_")

    def count_lines_in_file(self, xml_file):
        """Count total lines in XML file for comparison"""
        try:
            with open(xml_file, 'r', encoding='utf-8') as f:
                return sum(1 for _ in f)
        except:
            return 0

    def count_tallymessages(self, xml_file):
        """Count TALLYMESSAGE elements in the file"""
        print("Counting TALLYMESSAGE elements in file...")
        count = 0
        try:
            with open(xml_file, 'r', encoding='utf-8') as f:
                content = f.read()
                count = content.count('<TALLYMESSAGE')
            print(f"Found {count} TALLYMESSAGE elements in file")
        except Exception as e:
            print(f"Error counting TALLYMESSAGE elements: {e}")
        return count

    def parse_file(self, xml_file):
        """Parse the XML file and extract all TALLYMESSAGE elements"""
        print(f"Starting to parse {xml_file}...")
        
        # Count lines and TALLYMESSAGE elements
        self.debug_stats['total_lines'] = self.count_lines_in_file(xml_file)
        expected_messages = self.count_tallymessages(xml_file)
        
        print(f"Total lines in file: {self.debug_stats['total_lines']}")
        print(f"Expected TALLYMESSAGE elements: {expected_messages}")
        
        try:
            # Parse the entire file first to avoid iterparse issues
            print("Loading XML file...")
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            # Find all TALLYMESSAGE elements
            tallymessages = []
            
            # Try different possible paths
            for elem in root.iter():
                if elem.tag.endswith('TALLYMESSAGE'):
                    tallymessages.append(elem)
            
            print(f"Found {len(tallymessages)} TALLYMESSAGE elements to process")
            
            message_count = 0
            
            for elem in tallymessages:
                self.debug_stats['tallymessage_count'] += 1
                
                try:
                    record = {}
                    
                    # Get the main element type (UNIT, STOCKGROUP, etc.)
                    main_element = None
                    record_type = "UNKNOWN"
                    
                    # Look for the main data element (not namespace, not empty)
                    for child in elem:
                        child_tag = child.tag.split('}')[-1] if '}' in child.tag else child.tag
                        
                        # Skip common utility elements
                        if child_tag not in ['GUID', 'LANGUAGENAME', 'REPORTINGUQCDETAILS'] and not child_tag.endswith('.LIST'):
                            main_element = child
                            record_type = child_tag
                            break
                    
                    if main_element is not None:
                        # Parse the main element
                        self.parse_element(main_element, record)
                        
                        # Add record type for identification
                        record['RECORD_TYPE'] = record_type
                        
                        # Store in appropriate collection
                        if record:  # Only add non-empty records
                            self.records_by_type[record_type].append(record)
                            
                            # Track all fields for this type
                            for field in record.keys():
                                self.fields_by_type[record_type].add(field)
                            
                            message_count += 1
                        else:
                            self.debug_stats['empty_messages'] += 1
                    else:
                        self.debug_stats['skipped_messages'] += 1
                        print(f"Skipped TALLYMESSAGE with no main element. Children: {[child.tag for child in elem]}")
                
                except Exception as e:
                    self.debug_stats['parsing_errors'] += 1
                    print(f"Error processing TALLYMESSAGE #{self.debug_stats['tallymessage_count']}: {e}")
                    continue
                
                if message_count % 1000 == 0 and message_count > 0:
                    print(f"Processed {message_count} messages...")
            
            print(f"Successfully parsed {message_count} messages")
            self.print_debug_stats()
            self.save_to_csv()
            
        except Exception as e:
            print(f"Error parsing XML file: {e}")
            self.print_debug_stats()
            raise

    def print_debug_stats(self):
        """Print debugging statistics"""
        print(f"\n" + "="*50)
        print("DEBUG STATISTICS")
        print("="*50)
        print(f"Total lines in file: {self.debug_stats['total_lines']}")
        print(f"TALLYMESSAGE elements found: {self.debug_stats['tallymessage_count']}")
        print(f"Successfully parsed messages: {sum(len(records) for records in self.records_by_type.values())}")
        print(f"Skipped messages (no main element): {self.debug_stats['skipped_messages']}")
        print(f"Empty messages: {self.debug_stats['empty_messages']}")
        print(f"Parsing errors: {self.debug_stats['parsing_errors']}")

    def save_to_csv(self):
        """Save parsed data to CSV files (one per record type)"""
        if not self.records_by_type:
            print("No data found to save")
            return
        
        total_records = 0
        
        for record_type, records in self.records_by_type.items():
            if not records:
                continue
                
            # Get all fields for this record type, with RECORD_TYPE first
            all_fields = sorted(self.fields_by_type[record_type])
            if 'RECORD_TYPE' in all_fields:
                all_fields.remove('RECORD_TYPE')
                all_fields.insert(0, 'RECORD_TYPE')
            
            # Create CSV file for this record type
            csv_filename = f"tally_{record_type.lower()}.csv"
            csv_path = os.path.join(self.output_dir, csv_filename)
            
            try:
                with open(csv_path, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=all_fields, extrasaction='ignore')
                    writer.writeheader()
                    writer.writerows(records)
                
                print(f"Saved {len(records)} {record_type} records to {csv_path}")
                total_records += len(records)
                
            except Exception as e:
                print(f"Error saving {record_type} records: {e}")
        
        # Also create a combined file
        self.save_combined_csv()
        
        print(f"\nTotal records processed: {total_records}")
        print(f"Record types found: {list(self.records_by_type.keys())}")

    def save_combined_csv(self):
        """Save all records to a single combined CSV file"""
        if not self.records_by_type:
            return
        
        # Get all unique fields across all record types
        all_fields = set()
        for fields in self.fields_by_type.values():
            all_fields.update(fields)
        
        # Sort fields with RECORD_TYPE first
        all_fields = sorted(all_fields)
        if 'RECORD_TYPE' in all_fields:
            all_fields.remove('RECORD_TYPE')
            all_fields.insert(0, 'RECORD_TYPE')
        
        # Combine all records
        all_records = []
        for records in self.records_by_type.values():
            all_records.extend(records)
        
        # Save combined file
        csv_path = os.path.join(self.output_dir, "tally_all_data.csv")
        
        try:
            with open(csv_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=all_fields, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(all_records)
            
            print(f"Saved combined file with {len(all_records)} records to {csv_path}")
            
        except Exception as e:
            print(f"Error saving combined file: {e}")

    def get_summary(self):
        """Print a summary of the parsed data"""
        print("\n" + "="*50)
        print("PARSING SUMMARY")
        print("="*50)
        
        for record_type, records in self.records_by_type.items():
            print(f"\n{record_type}:")
            print(f"  Records: {len(records)}")
            print(f"  Fields: {len(self.fields_by_type[record_type])}")
            
            # Show sample field names
            sample_fields = sorted(list(self.fields_by_type[record_type]))[:10]
            print(f"  Sample fields: {', '.join(sample_fields)}")
            
            if sample_fields and len(sample_fields) > 10:
                print(f"  ... and {len(self.fields_by_type[record_type]) - 10} more fields")

    def analyze_structure(self, xml_file, max_messages=10):
        """Analyze the structure of the first few TALLYMESSAGE elements"""
        print(f"\nAnalyzing structure of first {max_messages} TALLYMESSAGE elements...")
        
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            count = 0
            for elem in root.iter():
                if elem.tag.endswith('TALLYMESSAGE') and count < max_messages:
                    count += 1
                    print(f"\nTALLYMESSAGE #{count}:")
                    print(f"  Children: {[child.tag.split('}')[-1] for child in elem]}")
                    
                    # Show first child structure
                    if len(elem) > 0:
                        first_child = elem[0]
                        print(f"  First child '{first_child.tag.split('}')[-1]}' has {len(first_child)} sub-elements")
                        if len(first_child) > 0:
                            print(f"    Sub-elements: {[sub.tag.split('}')[-1] for sub in first_child][:5]}...")
                
        except Exception as e:
            print(f"Error analyzing structure: {e}")


def main():
    """Main function to run the parser"""
    xml_file = "InventoryMaster.xml"
    
    if not os.path.exists(xml_file):
        print(f"Error: XML file '{xml_file}' not found!")
        return
    
    print("Starting Tally XML Parser...")
    parser = TallyXMLParser()
    
    # First, analyze the structure to understand what we're dealing with
    parser.analyze_structure(xml_file)
    
    try:
        parser.parse_file(xml_file)
        parser.get_summary()
        
    except Exception as e:
        print(f"Error during parsing: {e}")
        raise

if __name__ == '__main__':
    main()