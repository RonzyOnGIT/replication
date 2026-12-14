# Simple implementation of leader-based replication
# Focus is on the leader-base stuff, not so much database engine, so each node will have simple in-memory index table
# each record will be simple just {id: string value}
# 1 leader 3 followers
from node import Node
from node_type import NodeType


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


def write_to_followers():
    return None


# read method


# replication must be async

# followers must eventually converge to leader's state

def print_screen():
    print("Simple leader-based replication")
    print("---------Options---------")
    print("1. write")
    print("2. read")


if __name__ == "__main__":
    leader_node = Node(NodeType.LEADER)
    a = Node()
    b = Node()
    c = Node()
    # print_screen()

    # for now just test whether insert works
    write_to_leader({12: "testing first record"}, leader_node, 12)
    print(leader_node)


