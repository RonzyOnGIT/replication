# Simple implementation of leader-based replication
# Focus is on the leader-base stuff, not so much database engine, so each node will have simple in-memory index table
# each record will be simple just {id: string value}
# 1 leader 3 followers
from node import Node
from node_type import NodeType
from multiprocessing import Process
import os
import time


LEADER_NODES = 3

# write method
def write_to_leader(record: dict, leader_node: Node, record_id: int):
    # writes are performed on the head and then from head it writes to followers
    if not leader_node: 
        return 

    leader_node.insert_record(record, record_id)
    # wrote to leader, now have to replicate on all followers
    # to do next: figure out how to do this in parallel
    write_to_followers()
    return None

# the next parameter has to be the record to put int so that can be part of the kwargs
# this method spawns processes to begin write to all followers
def write_to_followers(record: dict, follower_nodes: list[Node], record_id: int):
    # this is routine that will be passed down to subprocesses
    follower_processes = []
    for follower in follower_nodes:
        kwargs = {
            "follower_node": follower,
            "record": record,
            "record_id": record_id
        }
        
        p = Process(target=write_to_follower, kwargs=kwargs)
        follower_processes.append(p)

    for process in follower_process:
        process.start()

    for process in follower_process:
        process.join()

    return None


def write_to_follower(args: dict):
    follower_node: Node = args["follower_node"]
    if not follower_node:
        return

    record_id = args["record_id"]
    record = args["record"]

    print("inserting record into follower node")
    follower_node.insert_record(record, record_id)

# read method - can read from leader or followers


# replication must be async
# followers must eventually converge to leader's state

def print_screen():
    print("Simple leader-based replication")
    print("---------Options---------")
    print("1. write")
    print("2. read")

def info():
    print('parent process:,', os.getppid())
    print('process id:,', os.getpid())

if __name__ == "__main__":
    leader_node = Node(NodeType.LEADER)

    # create all follower nodes and I guess also create all process for each one 
    # creating everything at once will cost spinning up time, but if running non stop than useful over lazy load
    follower_nodes = []
    for i in range(LEADER_NODES):
        leader_node.append(Node())

    # print_screen()

    # so Process() class takes keyword arguments (kwargs) but its not **kwargs, its just dictionary {} 
    # takes a target which is the method that the process will execute when run() is called
    # target uses the args parameter from process() as well as keyword arguments

    # process() just creates parent process object, not the actual subprocesses itself
    p1 = Process()
    # start() 
    p1.start()
    p1.join()

    p2 = Process()
    p3 = Process()
    print("--------Main process---------")
    print(f"parent process: {os.getppid()}")
    print(f"process id: {os.getpid()}")
    print("------------------------------")

    # ok so for today, I think maybe I can finally actually code some shit and implement functionality to write to follower
    p1 = Process(target=write_to_follower)
    p1.start()


#    write_to_leader({12: "testing first record"}, leader_node, 12)
#    print(leader_node)


