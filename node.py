from node_type import NodeType

class Node:
	# Each node will have index table
	# Type - leader or follower
	# Side note, but just learned that mutable types when used as default args in methods are persistent and are not destroyed after call, instead its created when method is defined rather than everytime method called
	def __init__(self, node_type: NodeType = NodeType.FOLLOWER, index_table = None):
		self.node_type = node_type
		if index_table is None:
			self.index_table = {}
		else:
			self.index_table = index_table

		if self.node_type == NodeType.LEADER:
			self.is_leader = True
		else:
			self.is_leader = False
		

	def insert_record(self, record: dict, record_id: int):
		if not record:
			return 

		self.index_table[record_id] = record
		

	def __str__(self):
		return f"{'Leader node' if self.is_leader else 'Follower node'}\tindex_table: {self.index_table}"
