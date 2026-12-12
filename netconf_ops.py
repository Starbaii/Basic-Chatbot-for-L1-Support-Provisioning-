# netconf_ops.py
from ncclient import manager
from config import DEVICE_IP, DEVICE_PORT, DEVICE_USER, DEVICE_PASS

def apply_and_verify(config_xml, verify_filter_xml):
    """Connects to device, pushes config, and reads back to verify."""
    with manager.connect(
        host=DEVICE_IP, 
        port=DEVICE_PORT,
        username=DEVICE_USER, 
        password=DEVICE_PASS,
        hostkey_verify=False,
        device_params={'name': 'default'},
        timeout=30
    ) as m:
        
        # 1. Push the configuration to the device
        m.edit_config(target='running', config=config_xml)
        
        # 2. Read the configuration back to verify it took effect
        result = m.get_config(source='running', filter=('subtree', verify_filter_xml))
        
        return result.data_xml

# --- THE 3 BASIC COMMANDS ---
# Note: The XML below is an example for a Cisco IOS-XE device. 
# If you are using a different vendor (Huawei, Juniper), the XML will be different.

def cmd1_change_description():
    """Command 1: Change interface description"""
    config = """
    <config>
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
            <interface>
                <name>GigabitEthernet1</name>
                <description>UPDATED-BY-L1-BOT</description>
            </interface>
        </interfaces>
    </config>
    """
    verify = """
    <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
            <name>GigabitEthernet1</name>
        </interface>
    </interfaces>
    """
    return apply_and_verify(config, verify)

def cmd2_create_loopback():
    """Command 2: Create a Loopback interface"""
    config = """
    <config>
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
            <interface>
                <name>Loopback100</name>
                <description>Created-by-Bot</description>
                <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
                <enabled>true</enabled>
            </interface>
        </interfaces>
    </config>
    """
    verify = """
    <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
            <name>Loopback100</name>
        </interface>
    </interfaces>
    """
    return apply_and_verify(config, verify)

def cmd3_disable_interface():
    """Command 3: Shut down an interface (Example: GigabitEthernet2)"""
    config = """
    <config>
        <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
            <interface>
                <name>GigabitEthernet2</name>
                <enabled>false</enabled>
            </interface>
        </interfaces>
    </config>
    """
    verify = """
    <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
        <interface>
            <name>GigabitEthernet2</name>
        </interface>
    </interfaces>
    """
    return apply_and_verify(config, verify)