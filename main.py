 ################################################################################
 # Copyright 2026 INTRIG
 #
 # Licensed under the Apache License, Version 2.0 (the "License");
 # you may not use this file except in compliance with the License.
 # You may obtain a copy of the License at
 #
 #     http://www.apache.org/licenses/LICENSE-2.0
 #
 # Unless required by applicable law or agreed to in writing, software
 # distributed under the License is distributed on an "AS IS" BASIS,
 # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 # See the License for the specific language governing permissions and
 # limitations under the License.
 ################################################################################

from src.data import *

topo = generator('main', sys.argv[1:])


# Recirculation port default 68
topo.addrec_port(196)
topo.addrec_port_user(68)


# Second pipeline recirculation port for custom bandwidth
#topo.addrec_port_bw("16/-", 0)

topo.addports_file("portConfigs.txt")

# Definition of Tofino Version, default is 1
topo.tofinoVersion(1) 

#Defining what each pipeline is going to run (e.g., SPINE. emulation or a custom P4 code)
topo.definePipelines("p1", "spine")


# Register shift for registers support. Here you need to fill with the maximum size of your registers.
topo.defineRegisterMaxSize(1000)

# Custom P4 code to be executed on the emulated switches
# Usage: addp4(p4_code_ID, p4_code_path) 
topo.addp4("p1", "p4src/simple_forward.p4")

#Routing mode selected. 2 is for user defined (the user is reponsible to create the table entries for forwarding)
topo.routing(2) #type for user defined routing, 0 for default routing

# Creating emulated switches with custom p4 codes
# Usage: addswitch(switch_ID, p4_code_ID)
topo.addswitch("sw1", "p1")

topo.addswitch("sw2", "p1")
topo.addswitch("sw3", "p1")
topo.addswitch("sw4", "p1")
topo.addswitch("sw5", "p1")

topo.addswitch("sw6", "p1")

topo.addswitch("sw7", "p1")
topo.addswitch("sw8", "p1")
topo.addswitch("sw9", "p1")
topo.addswitch("sw10", "p1")
topo.addswitch("sw11", "p1")

topo.addswitch("sw12", "p1")

topo.addswitch("sw13", "p1")


# Adding physical hosts to be connected in the topology
# Usage: addhost(host_ID, physical port/channel, D_P, bandwidth, AN, FEC, vlan_ID, host_IP)
topo.addhost("h1","5/0", 164, 100000000000, "False", "False", 1920, "192.168.0.10")

topo.addhost("h2","6/0", 172, 100000000000, "False", "False", 1920, "192.168.0.20")


# Adding links between hosts and emulated switches
# Usage: addlink(node1_ID, node2_ID, bw, pkt_loss, latency, jitter, jitter percentage, packet loss model (optional))
# Default packet loss model is Gilbert-Elliott
# Optional a pure percentage validation drom can be selected by defining the pkt_loss_model=0
# e.g., topo.addlink("h1","sw1", 1000000000, 10, 10, 0, 100, pkt_loss_model=0)

topo.addlink("h1","sw1", 100000000000, 0, 0, 0, 100)


topo.addlink("sw1","sw2", 100000000000, 0, 0, 0, 100)

topo.addlink("sw2","sw3", 100000000000, 0, 0, 0, 100)
topo.addlink("sw3","sw4", 100000000000, 0, 0, 0, 100)

topo.addlink("sw4","sw5", 100000000000, 0, 0, 0, 100)

topo.addlink("sw5","sw6", 100000000000, 0, 0, 0, 100)

topo.addlink("sw6","sw7", 100000000000, 0, 0, 0, 100)

topo.addlink("sw7","sw8", 100000000000, 0, 0, 0, 100)

topo.addlink("sw8","sw9", 100000000000, 0, 0, 0, 100)

topo.addlink("sw9","sw10", 100000000000, 0, 0, 0, 100)

topo.addlink("sw10","sw11", 100000000000, 0, 0, 0, 100)

topo.addlink("sw11","sw12", 100000000000, 0, 0, 0, 100)

topo.addlink("sw12","sw13", 100000000000, 0, 0, 0, 100)

topo.addlink("sw13","h2", 100000000000, 0, 0, 0, 100)


# Adding table entries for the emulated switches
# Usage: addtable(switch_ID, table_name), addaction(action_name), addmatch(key, value), addactionvalue(parameter_name, value)

# add table entry sw1
topo.addtable('sw1','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','140')
topo.addactionvalue('sw', '1')
topo.insert()


# add table entry sw1
topo.addtable('sw1','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','132')
topo.addactionvalue('sw', '0')
topo.insert()


# add table entry sw2
topo.addtable('sw2','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','148')
topo.addactionvalue('sw', '2')
topo.insert()


# add table entry sw2
topo.addtable('sw2','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','140')
topo.addactionvalue('sw', '1')
topo.insert()


# add table entry sw3
topo.addtable('sw3','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','156')
topo.addactionvalue('sw', '3')
topo.insert()


# add table entry sw3
topo.addtable('sw3','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','148')
topo.addactionvalue('sw', '2')
topo.insert()



# add table entry sw4
topo.addtable('sw4','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','180')
topo.addactionvalue('sw', '4')
topo.insert()


# add table entry sw4
topo.addtable('sw4','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','156')
topo.addactionvalue('sw', '3')
topo.insert()


# add table entry sw5
topo.addtable('sw5','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','188')
topo.addactionvalue('sw', '5')
topo.insert()


# add table entry sw5
topo.addtable('sw5','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','180')
topo.addactionvalue('sw', '4')
topo.insert()


# add table entry sw6
topo.addtable('sw6','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','184')
topo.addactionvalue('sw', '6')
topo.insert()


# add table entry sw6
topo.addtable('sw6','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','188')
topo.addactionvalue('sw', '5')
topo.insert()


# add table entry sw7
topo.addtable('sw7','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','176')
topo.addactionvalue('sw', '7')
topo.insert()


# add table entry sw7
topo.addtable('sw7','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','184')
topo.addactionvalue('sw', '6')
topo.insert()


# add table entry sw8
topo.addtable('sw8','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','168')
topo.addactionvalue('sw', '8')
topo.insert()


# add table entry sw8
topo.addtable('sw8','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','176')
topo.addactionvalue('sw', '7')
topo.insert()



# add table entry sw9
topo.addtable('sw9','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','160')
topo.addactionvalue('sw', '9')
topo.insert()


# add table entry sw9
topo.addtable('sw9','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','168')
topo.addactionvalue('sw', '8')
topo.insert()


# add table entry sw10
topo.addtable('sw10','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','144')
topo.addactionvalue('sw', '10')
topo.insert()


# add table entry sw10
topo.addtable('sw10','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','160')
topo.addactionvalue('sw', '9')
topo.insert()


# add table entry sw11
topo.addtable('sw11','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','152')
topo.addactionvalue('sw', '11')
topo.insert()


# add table entry sw11
topo.addtable('sw11','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','144')
topo.addactionvalue('sw', '10')
topo.insert()


# add table entry sw12
topo.addtable('sw12','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','128')
topo.addactionvalue('sw', '12')
topo.insert()


# add table entry sw12
topo.addtable('sw12','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','152')
topo.addactionvalue('sw', '11')
topo.insert()


# add table entry sw13
topo.addtable('sw13','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.20\')')
topo.addactionvalue('port','136')
topo.addactionvalue('sw', '13')
topo.insert()


# add table entry sw13
topo.addtable('sw13','SwitchIngress.forward')
topo.addaction('SwitchIngress.send')
topo.addmatch('dst_addr','IPAddress(\'192.168.0.10\')')
topo.addactionvalue('port','128')
topo.addactionvalue('sw', '12')
topo.insert()


#Standard generation mode (with all steps)
#Generate files
topo.verifier()
topo.generate_chassis()
topo.generate_ports()
topo.generate_p4rt()
topo.generate_bfrt()
topo.generate_p4code()
topo.generate_graph()
topo.parse_usercode()
topo.generate_setfiles()
topo.generate_multiprogram()
topo.printSwitches()
