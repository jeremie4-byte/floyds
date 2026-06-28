import unittest
import sys
sys.path.append('../')
import recursion.recursive_floyd as rf
from recursion.recursive_floyd import recursive_floyd_warshall, GRAPH, MAX_LENGTH, MIN_LEVEL, NO_PATH

class Test_Recursive_Floyd (unittest.TestCase):

    def setUp(self):
        """Allows proper set up of GRAPH which is then called automatically for a proper rest before unit testing"""
        rf.GRAPH = [
            [0,   7,  NO_PATH, 8],
            [NO_PATH,  0,  5,  NO_PATH],
            [NO_PATH, NO_PATH, 0,   2],
            [NO_PATH, NO_PATH, NO_PATH, 0]
        ]    
 
    def test_recursive_floyd_warshall(self):
        """ Verifies that te recursive function runs properly and produces the proper results."""
        try:
            recursive_floyd_warshall(MIN_LEVEL, MIN_LEVEL, MIN_LEVEL)
        except Exception as e:
            self.fail(f"recursive_floyd_warshall raised an exception: {e}")

    def test_graph_starting_points(self):
        """Verifies that all starting node points equate to 0 (no distance)."""
        self.assertEqual(rf.GRAPH[0][0], 0)
        self.assertEqual(rf.GRAPH[1][1], 0)
        self.assertEqual(rf.GRAPH[2][2], 0)
        self.assertEqual(rf.GRAPH[3][3], 0)

    def test_cheapest_distance(self):
        """Verifies that the cheapest distance is always picked whether through the direct inner_loop or through outer_loop"""
        recursive_floyd_warshall(MIN_LEVEL, MIN_LEVEL, MIN_LEVEL)
        self.assertEqual(rf.GRAPH[0][1], 7)
        self.assertEqual(rf.GRAPH[0][2], 12)
        self.assertEqual(rf.GRAPH[0][3], 8)
        self.assertEqual(rf.GRAPH[1][2], 5)
        self.assertEqual(rf.GRAPH[1][3], 7)
        self.assertEqual(rf.GRAPH[2][3], 2)

    def test_no_path(self):
        """Verifies that max sized paths 9impossible paths) are properly blocked off and not chosen by the algoritm."""
        recursive_floyd_warshall(MIN_LEVEL, MIN_LEVEL, MIN_LEVEL)
        self.assertEqual(rf.GRAPH[1][0], NO_PATH)
        self.assertEqual(rf.GRAPH[2][0], NO_PATH)
        self.assertEqual(rf.GRAPH[2][1], NO_PATH)
        self.assertEqual(rf.GRAPH[3][0], NO_PATH)
        self.assertEqual(rf.GRAPH[3][1], NO_PATH)
        self.assertEqual(rf.GRAPH[3][2], NO_PATH)

    def test_outer_loop_MAX_LENGTH(self):
        """Verifies that passing MAX_LENGTH as the outer loop immediately returns without modifying the graph."""
        recursive_floyd_warshall(MAX_LENGTH, MIN_LEVEL, MIN_LEVEL)
        self.assertEqual(rf.GRAPH[3][0], NO_PATH)
        self.assertEqual(rf.GRAPH[3][1], NO_PATH)
        self.assertEqual(rf.GRAPH[3][2], NO_PATH)
        self.assertEqual(rf.GRAPH[3][3], 0)

    def test_diagonal_is_zero(self):
        """Verifies that the distance from a point to itself is 0"""
        recursive_floyd_warshall(MIN_LEVEL, MIN_LEVEL, MIN_LEVEL)
        for i in range(rf.MAX_LENGTH):
            self.assertEqual(rf.GRAPH[i][i], 0)

if __name__ == '__main__':
    unittest.main()