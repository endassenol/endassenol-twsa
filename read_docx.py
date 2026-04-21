import zipfile
import xml.etree.ElementTree as ET

def read_docx(file_path):
    try:
        with zipfile.ZipFile(file_path) as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.XML(xml_content)
            # The namespace for w:t is usually '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'
            # We can just search for all text elements by stripping the namespace
            text_nodes = []
            for node in tree.iter():
                if node.tag.endswith('}t') and node.text:
                    text_nodes.append(node.text)
            print("\n".join(text_nodes))
    except Exception as e:
        print(f"Error reading docx: {e}")

if __name__ == '__main__':
    read_docx('c:/Users/endas/Desktop/twsa-dashboard-main/havzalar.docx')
