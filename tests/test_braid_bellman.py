import itertools
import math
import unittest

from src.braid_bellman import (
    finite_horizon_bellman,
    soft_finite_horizon_bellman,
)


class BraidBellmanTests(unittest.TestCase):
    def test_hard_bellman_matches_exhaustive_minimum(self) -> None:
        states = (0, 1, 2)
        actions = (-1, 1)

        def transition(state, action):
            return (state + action) % 3

        def stage_cost(_time, _state, action):
            return 0.0 if action == 1 else 1.0

        def terminal_cost(state):
            return 0.0 if state == 2 else math.inf

        horizon = 4
        values, _policies = finite_horizon_bellman(
            states=states,
            actions=actions,
            horizon=horizon,
            transition=transition,
            stage_cost=stage_cost,
            terminal_cost=terminal_cost,
        )
        exhaustive = []
        for word in itertools.product(actions, repeat=horizon):
            state = 0
            cost = 0.0
            for action in word:
                cost += stage_cost(0, state, action)
                state = transition(state, action)
            if state == 2:
                exhaustive.append(cost)
        self.assertEqual(values[0][0], min(exhaustive))

    def test_soft_bellman_is_negative_log_path_count(self) -> None:
        states = (0, 1)
        actions = (0, 1)

        def transition(state, action):
            return state ^ action

        values = soft_finite_horizon_bellman(
            states=states,
            actions=actions,
            horizon=6,
            temperature=1.0,
            transition=transition,
            stage_cost=lambda _time, _state, _action: 0.0,
            terminal_cost=lambda state: 0.0 if state == 0 else math.inf,
        )
        self.assertEqual(round(math.exp(-values[0][0])), 32)

    def test_invalid_temperature_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            soft_finite_horizon_bellman(
                states=(0,),
                actions=(0,),
                horizon=1,
                temperature=0.0,
                transition=lambda state, _action: state,
                stage_cost=lambda _time, _state, _action: 0.0,
                terminal_cost=lambda _state: 0.0,
            )


if __name__ == "__main__":
    unittest.main()
