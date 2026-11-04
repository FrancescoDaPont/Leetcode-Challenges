class Solution:
    def shortestPath(self, n: int, edges: list[list[int]], src: int) -> dict[int, int]:
        shortest_dict = {x: -1 for x in range(n)}
        dependency_dict = {y: [] for y in range(n)}
        shortest_dict[src] = 0
        to_explore = [src]
        explored = []

        for node in to_explore:
            new_tuples = []

            # Retrieve tuples of connections with current node
            for edge in edges:
                if edge[0] == node:
                    new_tuples.append(edge)

            for tuple in new_tuples:
                t_dst = tuple[1]
                t_distance = tuple[2]
                if t_dst not in to_explore and t_dst not in explored:
                    to_explore.append(t_dst)

                # Update distance
                compound_distance_from_src = shortest_dict[node] + t_distance
                if shortest_dict[t_dst] != -1:
                    if (compound_distance_from_src < shortest_dict[t_dst]):
                        shortest_dict[t_dst] = compound_distance_from_src
                        # Update dependent nodes
                        for dep in dependency_dict[t_dst]:
                            shortest_dict[dep[0]] = compound_distance_from_src + dep[1]
                        
                        dependency_dict[node].append([t_dst, t_distance])
                        # Pop other occurrences of the node
                        for nd, dependencies in dependency_dict.items():
                            if nd != node:
                                dependency_dict[nd] = [dep for dep in dependencies if dep[0] != t_dst]

                else:
                    shortest_dict[t_dst] = compound_distance_from_src
                    # Add destination to dependency of node
                    dependency_dict[node].append([t_dst, t_distance])

            # Update to_explore and explored lists
            explored.append(node)
            
        return shortest_dict


test_n = 5
test_edges = [[0,1,10], [0,2,3], [1,3,2], [2,1,4], [2,3,8], [2,4,2], [3,4,5]]
test_src = 0

solver = Solution()
result = solver.shortestPath(test_n, test_edges, test_src)

print("RESULT:\n\n", result)

# Solution given by Neetcode
"""class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = collections.defaultdict(list)
        for u, v, w in edges:
            adj[u].append((v, w))
            
        shortest_dict = {x: -1 for x in range(n)}
        min_heap = [(0, src)]
        
        while min_heap:
            d, u = heapq.heappop(min_heap)
            if shortest_dict[u] != -1:
                continue
            shortest_dict[u] = d
            for v, w in adj[u]:
                if shortest_dict[v] == -1:
                    heapq.heappush(min_heap, (d + w, v))
                    
        return shortest_dict"""