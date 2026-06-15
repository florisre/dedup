#!/usr/bin/env python3
"""
Streaming XML --> JSONL converter for DBLP (incollection only)
"""

import json
import xmltodict


def convert_xml_to_jsonl(xml_file_path, output_file_path):
    with open(output_file_path, "w", encoding="utf-8") as output_file:

        def handle_item(path, item):
            item["_type"] = path[-1][0] #
            output_file.write(json.dumps(item, ensure_ascii=False) + "\n")
            return True

        with open(xml_file_path, "rb") as xml_file:
            xmltodict.parse(
                xml_file,
                item_depth=2,
                item_callback=handle_item,
                force_list=("author", "editor"),
            )

def main():
    """
    Main function to execute the conversion process.
    """
    xml_file = "data/dblp/dblp.xml"
    output_file = "data/dblp/dblp.jsonl"

    try:
        print(f"Converting {xml_file} → {output_file} ...")
        convert_xml_to_jsonl(xml_file, output_file)
        print("Done.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()