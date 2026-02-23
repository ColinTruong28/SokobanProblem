from search import Problem

#  __   __                  ____          _         _   _
#  \ \ / /__  _   _ _ __   / ___|___   __| | ___   | | | | ___ _ __ ___
#   \ V / _ \| | | | '__| | |   / _ \ / _` |/ _ \  | |_| |/ _ \ '__/ _ \
#    | | (_) | |_| | |    | |__| (_) | (_| |  __/  |  _  |  __/ | |  __/
#    |_|\___/ \__,_|_|     \____\___/ \__,_|\___|  |_| |_|\___|_|  \___|
class Sokoban(Problem):
    """
    A Sokoban problem instance for search algorithms.
    Come up with your own representation for the state.
    """
    wall = '%'
    player_loc = 'P'
    box = 'b'
    goal = '.'
    box_on_goal = 'B'
    emptySpace = ' '

   

    def __init__(self, board):
        """
        Initializes the Sokoban problem.
        :param board: List of strings, each string represent a row of the game board
        """
        self.walls = {}
        self.goals = {}
        self.boxes = {}
        self.player = (0,0)
        
        # Remember to call the parent constructor with initial state
        # super().__init__(...)
        for r in range(len(board)):
            for c in range(len(board[r])):                
                if board[r][c] == self.wall:
                    self.walls[(r, c)] = True
                elif board[r][c] in (self.goal, self.box_on_goal):
                    self.goals[(r, c)] = True
                    if board[r][c] == self.box_on_goal:
                        self.boxes[(r, c)] = True
                elif board[r][c] in (self.box, self.box_on_goal):
                    self.boxes[(r, c)] = True
                elif board[r][c] == self.player_loc:
                    self.player = (r, c)


        initial = (self.player, frozenset(self.boxes.keys()))
        
        self.height = len(board)
        self.width = max(len(row) for row in board)
        super().__init__(initial)


    def actions(self, state):
        """Returns the list of valid actions from the current state."""
        up = False
        down = False
        left = False
        right = False

        player = state[0]
        boxes = state[1]

        # Up
        if (player[0]-1, player[1]) not in self.walls:
            if (player[0]-1, player[1]) in boxes:
                if (player[0]-2, player[1]) not in self.walls and (player[0]-2, player[1]) not in boxes:
                    up = True
            else:
                up = True
        # Down
        if (player[0]+1, player[1]) not in self.walls:
            if (player[0]+1, player[1]) in boxes:
                if (player[0]+2, player[1]) not in self.walls and (player[0]+2, player[1]) not in boxes:
                    down = True
            else:
                down = True
        # Left
        if (player[0], player[1]-1) not in self.walls:
            if (player[0], player[1]-1) in boxes:
                if (player[0], player[1]-2) not in self.walls and (player[0], player[1]-2) not in boxes:
                    left = True
            else:
                left = True

        # Right
        if (player[0], player[1]+1) not in self.walls:
            if (player[0], player[1]+1) in boxes:
                if (player[0], player[1]+2) not in self.walls and (player[0], player[1]+2) not in boxes:
                    right = True
            else:
                right = True
        
        potential_moves = set()
        if up:
            potential_moves.add('U')
        if down:
            potential_moves.add('D')
        if left:
            potential_moves.add('L')
        if right:
            potential_moves.add('R')

        return list(potential_moves)


    def result(self, state, action):
        """Returns the resulting state after applying the action."""
        if action == "U":
            if (state[0][0]-1, state[0][1]) in state[1]:
                new_boxes = set(state[1])
                new_boxes.remove((state[0][0]-1, state[0][1]))
                new_boxes.add((state[0][0]-2, state[0][1]))
                new_player_pose = (state[0][0]-1, state[0][1])
                return (new_player_pose, frozenset(new_boxes))
            else:
                new_player_pose = (state[0][0]-1, state[0][1])
                return (new_player_pose, state[1]) 
            
        if action == "D":
            if (state[0][0]+1, state[0][1]) in state[1]:
                new_boxes = set(state[1])
                new_boxes.remove((state[0][0]+1, state[0][1]))
                new_boxes.add((state[0][0]+2, state[0][1]))
                new_player_pose = (state[0][0]+1, state[0][1])
                return (new_player_pose, frozenset(new_boxes))
            else:
                new_player_pose = (state[0][0]+1, state[0][1])
                return (new_player_pose, state[1])

        if action == "L":
            if (state[0][0], state[0][1]-1) in state[1]:
                new_boxes = set(state[1])
                new_boxes.remove((state[0][0], state[0][1]-1))
                new_boxes.add((state[0][0], state[0][1]-2))
                new_player_pose = (state[0][0], state[0][1]-1)
                return (new_player_pose, frozenset(new_boxes))
            else:
                new_player_pose = (state[0][0], state[0][1]-1)
                return (new_player_pose, state[1])

        if action == "R":
            if (state[0][0], state[0][1]+1) in state[1]:
                new_boxes = set(state[1])
                new_boxes.remove((state[0][0], state[0][1]+1))
                new_boxes.add((state[0][0], state[0][1]+2))
                new_player_pose = (state[0][0], state[0][1]+1)
                return (new_player_pose, frozenset(new_boxes))
            else:
                new_player_pose = (state[0][0], state[0][1]+1)
                return (new_player_pose, state[1])

    def is_goal(self, state):
        """Checks if all boxes are on goal positions."""
        for box in state[1]:
            if box not in self.goals:
                return False
        return True

    def h(self, state):
        """Heuristic function for the problem. This should return a
        non-negative estimate of the cost to reach the goal from the
        given state."""
        total_distance = 0
        for box in state[1]:
            min_distance = float('inf')
            for goal in self.goals:
                distance = abs(box[0] - goal[0]) + abs(box[1] - goal[1])
                if distance < min_distance:
                    min_distance = distance
            total_distance += min_distance
        return total_distance
