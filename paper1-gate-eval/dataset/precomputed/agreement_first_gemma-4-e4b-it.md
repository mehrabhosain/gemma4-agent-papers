{
  "runs2\\gemma-4-e4b-it": {
    "mode": "first attempt (code0, hid0; inputs from docstrings + code0)",
    "majority": {
      "n": 492,
      "accepted": 320,
      "correct_accepted": 299,
      "false_accepted": 21,
      "yield_per_100": 60.77235772357724,
      "false_accepts_per_100": 4.2682926829268295,
      "precision": 0.934375
    },
    "all_seeds_agree": {
      "n": 492,
      "accepted": 234,
      "correct_accepted": 216,
      "false_accepted": 18,
      "yield_per_100": 43.90243902439025,
      "false_accepts_per_100": 3.658536585365854,
      "precision": 0.9230769230769231
    },
    "tasks": [
      {
        "task_id": "HumanEval/0",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "has_close_elements",
        "inputs": [
          {
            "args": "([1.0, 2.0, 3.0], 0.5)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0, 1.0, 5.0], 0.001)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0], 0.1)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 10.0], 100.0)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0], 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "([], 0.1)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.0], 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.99], 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "([], 1.0)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/1",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "separate_paren_groups",
        "inputs": [
          {
            "args": "('( ) (( )) (( )( ))',)",
            "kwargs": "{}"
          },
          {
            "args": "('()(())()',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ( ( ( ) ) ) ',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('() ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()) ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('  ',)",
            "kwargs": "{}"
          },
          {
            "args": "('()(())',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ( ) ',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/10",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "make_palindrome",
        "inputs": [
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('cat',)",
            "kwargs": "{}"
          },
          {
            "args": "('cata',)",
            "kwargs": "{}"
          },
          {
            "args": "('racecar',)",
            "kwargs": "{}"
          },
          {
            "args": "('ababa',)",
            "kwargs": "{}"
          },
          {
            "args": "('google',)",
            "kwargs": "{}"
          },
          {
            "args": "('aba',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1,
          1
        ]
      },
      {
        "task_id": "HumanEval/100",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "make_a_pile",
        "inputs": [
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/101",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "words_string",
        "inputs": [
          {
            "args": "('Hi, my name is John',)",
            "kwargs": "{}"
          },
          {
            "args": "('One, two, three, four, five, six',)",
            "kwargs": "{}"
          },
          {
            "args": "('Apple Banana Cherry',)",
            "kwargs": "{}"
          },
          {
            "args": "('  Start, middle  end ',)",
            "kwargs": "{}"
          },
          {
            "args": "('A B C D',)",
            "kwargs": "{}"
          },
          {
            "args": "('  Word1 , Word2   Word3,Word4 ',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello world Python',)",
            "kwargs": "{}"
          },
          {
            "args": "('  A, B , C ',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/102",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "choose_num",
        "inputs": [
          {
            "args": "(12, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(15, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 11)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(11, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(15, 17)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(18, 19)",
            "kwargs": "{}"
          },
          {
            "args": "(19, 19)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/103",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "rounded_avg",
        "inputs": [
          {
            "args": "(1, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 20)",
            "kwargs": "{}"
          },
          {
            "args": "(20, 33)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2,
          1
        ]
      },
      {
        "task_id": "HumanEval/104",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "unique_digits",
        "inputs": [
          {
            "args": "([15, 33, 1422, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([152, 323, 1422, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 13, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 11, 3, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 11, 3, 77],)",
            "kwargs": "{}"
          },
          {
            "args": "([20, 44, 68],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/105",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "by_length",
        "inputs": [
          {
            "args": "([2, 1, 1, 4, 5, 8, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -1, 55],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 100],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/106",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "f",
        "inputs": [
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/107",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "even_odd_palindrome",
        "inputs": [
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(1000,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/108",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "count_nums",
        "inputs": [
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 11, -11],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-123],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-12],)",
            "kwargs": "{}"
          },
          {
            "args": "([123, -123, 0, -50],)",
            "kwargs": "{}"
          },
          {
            "args": "([-123, 10, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -11],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/109",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "move_one_ball",
        "inputs": [
          {
            "args": "([3, 4, 5, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 5, 4, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 3, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 2, 3],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/11",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "string_xor",
        "inputs": [
          {
            "args": "('010', '110')",
            "kwargs": "{}"
          },
          {
            "args": "('0000', '1111')",
            "kwargs": "{}"
          },
          {
            "args": "('1010', '1010')",
            "kwargs": "{}"
          },
          {
            "args": "('000', '000')",
            "kwargs": "{}"
          },
          {
            "args": "('10101', '10101')",
            "kwargs": "{}"
          },
          {
            "args": "('1', '0')",
            "kwargs": "{}"
          },
          {
            "args": "('0', '0')",
            "kwargs": "{}"
          },
          {
            "args": "('0000', '0000')",
            "kwargs": "{}"
          },
          {
            "args": "('1111', '1111')",
            "kwargs": "{}"
          },
          {
            "args": "('1010', '0101')",
            "kwargs": "{}"
          },
          {
            "args": "('100', '101')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/110",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "exchange",
        "inputs": [
          {
            "args": "([1, 2, 3, 4], [2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], [1, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], [1, 2, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], [1, 5, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [2, 4, 6])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8], [1, 2])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7], [2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6], [1, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [2, 1, 1])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], [2, 4, 1])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/111",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "histogram",
        "inputs": [
          {
            "args": "('a b c',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b b a',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c a b',)",
            "kwargs": "{}"
          },
          {
            "args": "('b b b b a',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          },
          {
            "args": "('a  b',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/112",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "reverse_delete",
        "inputs": [
          {
            "args": "('abcde', 'ae')",
            "kwargs": "{}"
          },
          {
            "args": "('abcdef', 'b')",
            "kwargs": "{}"
          },
          {
            "args": "('abcdedcba', 'ab')",
            "kwargs": "{}"
          },
          {
            "args": "('xyz', 'xyz')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', '')",
            "kwargs": "{}"
          },
          {
            "args": "('aaa', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('racecar', 'z')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 5,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/113",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "odd_count",
        "inputs": [
          {
            "args": "(['1234567'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['3', '11111111'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['24680'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['13579'],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['2468'],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2,
          1
        ]
      },
      {
        "task_id": "HumanEval/114",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "minSubArraySum",
        "inputs": [
          {
            "args": "([2, 3, 4, 1, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([100],)",
            "kwargs": "{}"
          },
          {
            "args": "([-50],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -2, -10, 3, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 1, -3, 4, -1, 2, 1, -5, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/115",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "max_fill",
        "inputs": [
          {
            "args": "([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([[0, 0, 0], [0, 0, 0]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 0]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1], [1, 1]], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1, 1]], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1, 1, 1]], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1, 1, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1], [1, 1]], 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/116",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sort_array",
        "inputs": [
          {
            "args": "([1, 5, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, -3, -4, -5, -6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 2, 3, 4],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/117",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "select_words",
        "inputs": [
          {
            "args": "('Mary had a little lamb', 4)",
            "kwargs": "{}"
          },
          {
            "args": "('Mary had a little lamb', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('simple white space', 2)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello world', 4)",
            "kwargs": "{}"
          },
          {
            "args": "('Uncle sam', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou', 1)",
            "kwargs": "{}"
          },
          {
            "args": "('', 1)",
            "kwargs": "{}"
          },
          {
            "args": "('', 2)",
            "kwargs": "{}"
          },
          {
            "args": "('aei ou', 1)",
            "kwargs": "{}"
          },
          {
            "args": "('aei oiu', 0)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/118",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "get_closest_vowel",
        "inputs": [
          {
            "args": "('yogurt',)",
            "kwargs": "{}"
          },
          {
            "args": "('FULL',)",
            "kwargs": "{}"
          },
          {
            "args": "('quick',)",
            "kwargs": "{}"
          },
          {
            "args": "('ab',)",
            "kwargs": "{}"
          },
          {
            "args": "('strength',)",
            "kwargs": "{}"
          },
          {
            "args": "('bacaDobe',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('cat',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythm',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple',)",
            "kwargs": "{}"
          },
          {
            "args": "('babes',)",
            "kwargs": "{}"
          },
          {
            "args": "('testa',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/119",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "match_parens",
        "inputs": [
          {
            "args": "(['()(', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "([')', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(', ')', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['((', '))'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['()', '()'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['((', '('],)",
            "kwargs": "{}"
          },
          {
            "args": "(['()', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "([')', '(('],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/12",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "longest",
        "inputs": [
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', 'c'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'bb', 'ccc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 'world', 'test'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['solo'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['long', 'short', 'long'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['only'],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/120",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "maximum",
        "inputs": [
          {
            "args": "([-3, -4, 5], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([4, -4, 4], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([-3, 2, 1, 2, -1, -2, 1], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 5, 1], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 3], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -20], 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/121",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "solution",
        "inputs": [
          {
            "args": "([5, 8, 7, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 3, 3, 3, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([30, 13, 24, 321],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([9],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/122",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "add_elements",
        "inputs": [
          {
            "args": "([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 99, 5], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 50, 200, 1], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 1000, 2000], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 99, 2], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 500, 1000, 200], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 50, 99], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 500, 123, 999], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1234, 5, 678, 90], 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/123",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "get_odd_collatz",
        "inputs": [
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(16,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/124",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "valid_date",
        "inputs": [
          {
            "args": "('03-11-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('15-01-2012',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-0-2040',)",
            "kwargs": "{}"
          },
          {
            "args": "('06-04-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('06/04/2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('13-15-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-31-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-30-2023',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-29-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-29-2023',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-30-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('03-00-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('13-10-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-01-2023',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/125",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "split_words",
        "inputs": [
          {
            "args": "('Hello world!',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello,world!',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdef',)",
            "kwargs": "{}"
          },
          {
            "args": "('one  two',)",
            "kwargs": "{}"
          },
          {
            "args": "('a,b,c',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBcD1',)",
            "kwargs": "{}"
          },
          {
            "args": "('one,two,three',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABCDE',)",
            "kwargs": "{}"
          },
          {
            "args": "('ace',)",
            "kwargs": "{}"
          },
          {
            "args": "('bdf',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/126",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_sorted",
        "inputs": [
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2, 3, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2, 4, 5, 6, 7],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/127",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "intersection",
        "inputs": [
          {
            "args": "((1, 2), (2, 3))",
            "kwargs": "{}"
          },
          {
            "args": "((-1, 1), (0, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((-3, -1), (-5, 5))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 5), (1, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 2), (3, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 5), (2, 6))",
            "kwargs": "{}"
          },
          {
            "args": "((5, 5), (5, 5))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 3), (2, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 4), (1, 4))",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/128",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "prod_signs",
        "inputs": [
          {
            "args": "([1, 2, 2, -4],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/129",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "minPath",
        "inputs": [
          {
            "args": "([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/13",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "greatest_common_divisor",
        "inputs": [
          {
            "args": "(3, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(25, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-25, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, -18)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(18, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 27)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(25, -15)",
            "kwargs": "{}"
          },
          {
            "args": "(-25, -15)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/130",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "tri",
        "inputs": [],
        "skipped_calls": 3,
        "errors": [
          "no extractable inputs",
          "no extractable inputs",
          "no extractable inputs"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/131",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "digits",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(235,)",
            "kwargs": "{}"
          },
          {
            "args": "(135,)",
            "kwargs": "{}"
          },
          {
            "args": "(2468,)",
            "kwargs": "{}"
          },
          {
            "args": "(9087,)",
            "kwargs": "{}"
          },
          {
            "args": "(246,)",
            "kwargs": "{}"
          },
          {
            "args": "(103,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/132",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_nested",
        "inputs": [
          {
            "args": "('[[]]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[]]]]]]][[[[[]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[][]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[[][]]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[[]][[',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('[',)",
            "kwargs": "{}"
          },
          {
            "args": "(']',)",
            "kwargs": "{}"
          },
          {
            "args": "('[[[]]]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[][[]]',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          null,
          "syntax error",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/133",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sum_squares",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 4, 9],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.4, 4.2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2.4, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1.1],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/134",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "check_if_last_char_is_a_letter",
        "inputs": [
          {
            "args": "('apple pie',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple pi e',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple pi e ',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('test a',)",
            "kwargs": "{}"
          },
          {
            "args": "('test 1',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('1',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple pie.',)",
            "kwargs": "{}"
          },
          {
            "args": "('word test e',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple pie!',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/135",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "can_arrange",
        "inputs": [
          {
            "args": "([1, 2, 4, 3, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 2, 3, 4],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/136",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "largest_smallest_integers",
        "inputs": [
          {
            "args": "([2, 4, 1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 5, -1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 2, 0, 8, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-3, -1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -10, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 2, -1, 10, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, -5, 0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/137",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "compare_one",
        "inputs": [
          {
            "args": "(1, 2.5)",
            "kwargs": "{}"
          },
          {
            "args": "(1, '2,3')",
            "kwargs": "{}"
          },
          {
            "args": "('5,1', '6')",
            "kwargs": "{}"
          },
          {
            "args": "('1', 1)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5.0)",
            "kwargs": "{}"
          },
          {
            "args": "('3.14', 3.14)",
            "kwargs": "{}"
          },
          {
            "args": "('apple', 'banana')",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "('5', '5.0')",
            "kwargs": "{}"
          },
          {
            "args": "('10', 5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          "execution error or missing result",
          "syntax error",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/138",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_equal_to_sum_even",
        "inputs": [
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(20,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/139",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "special_factorial",
        "inputs": [
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/14",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "all_prefixes",
        "inputs": [
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          },
          {
            "args": "('banana',)",
            "kwargs": "{}"
          },
          {
            "args": "('x',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/140",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fix_spaces",
        "inputs": [
          {
            "args": "('Example',)",
            "kwargs": "{}"
          },
          {
            "args": "('Example 1',)",
            "kwargs": "{}"
          },
          {
            "args": "(' Example 2',)",
            "kwargs": "{}"
          },
          {
            "args": "(' Example   3',)",
            "kwargs": "{}"
          },
          {
            "args": "('A  B',)",
            "kwargs": "{}"
          },
          {
            "args": "('A   B  C',)",
            "kwargs": "{}"
          },
          {
            "args": "('Test  ',)",
            "kwargs": "{}"
          },
          {
            "args": "('A B   C  D',)",
            "kwargs": "{}"
          },
          {
            "args": "('A  B   C D',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/141",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "file_name_check",
        "inputs": [
          {
            "args": "('example.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('1example.dll',)",
            "kwargs": "{}"
          },
          {
            "args": "('example.pdf',)",
            "kwargs": "{}"
          },
          {
            "args": "('file1234.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('filename',)",
            "kwargs": "{}"
          },
          {
            "args": "('file.name.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('file123.dll',)",
            "kwargs": "{}"
          },
          {
            "args": "('example.jpg',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc.exe',)",
            "kwargs": "{}"
          },
          {
            "args": "('a.b.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('_file.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('example.txt.bak',)",
            "kwargs": "{}"
          },
          {
            "args": "('A1b2C3.exe',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/142",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sum_squares",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 2, -1, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30, 40, 50],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          "execution error or missing result",
          "syntax error",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/143",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "words_in_sentence",
        "inputs": [
          {
            "args": "('This is a test',)",
            "kwargs": "{}"
          },
          {
            "args": "('lets go for swimming',)",
            "kwargs": "{}"
          },
          {
            "args": "('to it and five',)",
            "kwargs": "{}"
          },
          {
            "args": "('four eight ten',)",
            "kwargs": "{}"
          },
          {
            "args": "('prime',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple pear fig',)",
            "kwargs": "{}"
          },
          {
            "args": "('four five',)",
            "kwargs": "{}"
          },
          {
            "args": "('seven',)",
            "kwargs": "{}"
          },
          {
            "args": "('four',)",
            "kwargs": "{}"
          },
          {
            "args": "('four seven eight',)",
            "kwargs": "{}"
          },
          {
            "args": "('two three five seven',)",
            "kwargs": "{}"
          },
          {
            "args": "('a bb c d',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/144",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "simplify",
        "inputs": [
          {
            "args": "('1/5', '5/1')",
            "kwargs": "{}"
          },
          {
            "args": "('1/6', '2/1')",
            "kwargs": "{}"
          },
          {
            "args": "('7/10', '10/2')",
            "kwargs": "{}"
          },
          {
            "args": "('3/4', '8/3')",
            "kwargs": "{}"
          },
          {
            "args": "('1/2', '1/3')",
            "kwargs": "{}"
          },
          {
            "args": "('2/1', '3/1')",
            "kwargs": "{}"
          },
          {
            "args": "('3/2', '4/3')",
            "kwargs": "{}"
          },
          {
            "args": "('1/2', '1/2')",
            "kwargs": "{}"
          },
          {
            "args": "('2/3', '3/2')",
            "kwargs": "{}"
          },
          {
            "args": "('1/3', '1/3')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/145",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "order_by_points",
        "inputs": [
          {
            "args": "([1, 11, -1, -11, -12],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 11],)",
            "kwargs": "{}"
          },
          {
            "args": "([50, 5, 500],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 100],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -1, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([12, 21, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -2, -55],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/146",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "specialFilter",
        "inputs": [
          {
            "args": "([15, -73, 14, -15],)",
            "kwargs": "{}"
          },
          {
            "args": "([33, -2, -3, 45, 21, 109],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 25, 10, 9, -13, 99],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 11, 135, 121],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 97, 103, 55, 123, 10],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/147",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "get_max_triples",
        "inputs": [],
        "skipped_calls": 1,
        "errors": [
          "no extractable inputs",
          "no extractable inputs",
          "no extractable inputs"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/148",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "bf",
        "inputs": [
          {
            "args": "('Jupiter', 'Neptune')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Mercury')",
            "kwargs": "{}"
          },
          {
            "args": "('Mercury', 'Uranus')",
            "kwargs": "{}"
          },
          {
            "args": "('Neptune', 'Jupiter')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Pluto')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Mars')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Mars')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Earth')",
            "kwargs": "{}"
          },
          {
            "args": "('Moon', 'Asteroid')",
            "kwargs": "{}"
          },
          {
            "args": "('Mercury', 'Pluto')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/149",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sorted_list_sum",
        "inputs": [
          {
            "args": "(['aa', 'a', 'aaa'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['ab', 'a', 'aaa', 'cd'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['b', 'cc', 'aa', 'dd', 'eeee', 'bb'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'aaa', 'bbbbb'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['b', 'aa', 'cc', 'dd', 'eeee', 'bb'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'bbb', 'ccccc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['b', 'a', 'cc', 'dddd'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['zz', 'aa', 'bb'],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/15",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "string_sequence",
        "inputs": [
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/150",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "x_or_y",
        "inputs": [
          {
            "args": "(7, 34, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(15, 8, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 100, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 100, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 100, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 10, 20)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 10, 20)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/151",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "double_the_difference",
        "inputs": [
          {
            "args": "([1, 3, 2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.5, 3, 'a'],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3.5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3.5, 'a', 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 3],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/152",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "compare",
        "inputs": [
          {
            "args": "([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2])",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2])",
            "kwargs": "{}"
          },
          {
            "args": "([10, -5, 0], [10, -5, 0])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1], [2, 2, 2])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1], [5, 5, 5])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/153",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "Strongest_Extension",
        "inputs": [
          {
            "args": "('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed'])",
            "kwargs": "{}"
          },
          {
            "args": "('my_class', ['AA', 'Be', 'CC'])",
            "kwargs": "{}"
          },
          {
            "args": "('TestClass', ['A', 'b', 'CCC'])",
            "kwargs": "{}"
          },
          {
            "args": "('TieTest', ['X', 'Yy', 'Z'])",
            "kwargs": "{}"
          },
          {
            "args": "('TestClass', ['aB', 'cD'])",
            "kwargs": "{}"
          },
          {
            "args": "('Single', ['OnlyOne'])",
            "kwargs": "{}"
          },
          {
            "args": "('TestClass', ['A1', 'B2', 'C3'])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/154",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "cycpattern_check",
        "inputs": [
          {
            "args": "('abcd', 'abd')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', 'ell')",
            "kwargs": "{}"
          },
          {
            "args": "('whassup', 'psus')",
            "kwargs": "{}"
          },
          {
            "args": "('abab', 'baa')",
            "kwargs": "{}"
          },
          {
            "args": "('efef', 'eeff')",
            "kwargs": "{}"
          },
          {
            "args": "('himenss', 'simen')",
            "kwargs": "{}"
          },
          {
            "args": "('apple', 'app')",
            "kwargs": "{}"
          },
          {
            "args": "('abcde', 'cde')",
            "kwargs": "{}"
          },
          {
            "args": "('short', 'muchlonger')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', '')",
            "kwargs": "{}"
          },
          {
            "args": "('', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('', '')",
            "kwargs": "{}"
          },
          {
            "args": "('abcde', 'bcd')",
            "kwargs": "{}"
          },
          {
            "args": "('abcde', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('anything', '')",
            "kwargs": "{}"
          },
          {
            "args": "('short', 'longerstring')",
            "kwargs": "{}"
          },
          {
            "args": "('test', 'test')",
            "kwargs": "{}"
          },
          {
            "args": "('bca', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'bca')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'def')",
            "kwargs": "{}"
          },
          {
            "args": "('ab', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('apple', 'p')",
            "kwargs": "{}"
          },
          {
            "args": "('apple', 'z')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/155",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "even_odd_count",
        "inputs": [
          {
            "args": "(-12,)",
            "kwargs": "{}"
          },
          {
            "args": "(123,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(2468,)",
            "kwargs": "{}"
          },
          {
            "args": "(13579,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(1357,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(-8,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/156",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "int_to_mini_roman",
        "inputs": [
          {
            "args": "(19,)",
            "kwargs": "{}"
          },
          {
            "args": "(152,)",
            "kwargs": "{}"
          },
          {
            "args": "(426,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(1000,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(99,)",
            "kwargs": "{}"
          },
          {
            "args": "(58,)",
            "kwargs": "{}"
          },
          {
            "args": "(39,)",
            "kwargs": "{}"
          },
          {
            "args": "(399,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/157",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "right_angle_triangle",
        "inputs": [
          {
            "args": "(3, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 12, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 13, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(1.0, 1.0, 1.5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 3, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2, 3)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/158",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "find_max",
        "inputs": [
          {
            "args": "(['name', 'of', 'string'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['name', 'enam', 'game'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['aaaaaaa', 'bb', 'cc'],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['abc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bab', 'aba'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'ab', 'abcde'],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/159",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "eat",
        "inputs": [
          {
            "args": "(5, 6, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 8, 9)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 11, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 0, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 6, 0)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/16",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "count_distinct_characters",
        "inputs": [
          {
            "args": "('xyzXYZ',)",
            "kwargs": "{}"
          },
          {
            "args": "('Jerry',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('AAAAA',)",
            "kwargs": "{}"
          },
          {
            "args": "('a1A!a',)",
            "kwargs": "{}"
          },
          {
            "args": "('aaaaA',)",
            "kwargs": "{}"
          },
          {
            "args": "('aA1bB!',)",
            "kwargs": "{}"
          },
          {
            "args": "('AAAAa',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abc1aB',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/160",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "do_algebra",
        "inputs": [
          {
            "args": "(['+', '*', '-'], [2, 3, 4, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['+', '*'], [10, 2, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['//', '**'], [10, 3, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['-'], [100, 45])",
            "kwargs": "{}"
          },
          {
            "args": "(['+'], [10, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['**', '//', '+'], [2, 3, 4, 1])",
            "kwargs": "{}"
          },
          {
            "args": "(['*'], [5, 6])",
            "kwargs": "{}"
          },
          {
            "args": "(['*', '+'], [10, 2, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['//', '**', '+'], [10, 3, 2, 1])",
            "kwargs": "{}"
          },
          {
            "args": "(['-'], [100, 1])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1,
          1
        ]
      },
      {
        "task_id": "HumanEval/161",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "solve",
        "inputs": [
          {
            "args": "('1234',)",
            "kwargs": "{}"
          },
          {
            "args": "('ab',)",
            "kwargs": "{}"
          },
          {
            "args": "('#a@C',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABC',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('HeLlO123',)",
            "kwargs": "{}"
          },
          {
            "args": "('x',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/162",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "string_to_md5",
        "inputs": [
          {
            "args": "('Hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('test',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/163",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "generate_integers",
        "inputs": [
          {
            "args": "(2, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(11, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(9, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(6, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 14)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/17",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "parse_music",
        "inputs": [
          {
            "args": "('o o| .| o| o| .| .| .| .| o o',)",
            "kwargs": "{}"
          },
          {
            "args": "('o o| .|',)",
            "kwargs": "{}"
          },
          {
            "args": "('o o o',)",
            "kwargs": "{}"
          },
          {
            "args": "('.| .| .|',)",
            "kwargs": "{}"
          },
          {
            "args": "('o| .| o',)",
            "kwargs": "{}"
          },
          {
            "args": "('o| .| o| .|',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/18",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "how_many_times",
        "inputs": [
          {
            "args": "('', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('aaa', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('aaaa', 'aa')",
            "kwargs": "{}"
          },
          {
            "args": "('abcde', 'f')",
            "kwargs": "{}"
          },
          {
            "args": "('banana', 'na')",
            "kwargs": "{}"
          },
          {
            "args": "('ababab', 'aba')",
            "kwargs": "{}"
          },
          {
            "args": "('test', 'test')",
            "kwargs": "{}"
          },
          {
            "args": "('test', '')",
            "kwargs": "{}"
          },
          {
            "args": "('', '')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'd')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', 'hello')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', '')",
            "kwargs": "{}"
          },
          {
            "args": "('a', 'aa')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abc')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/19",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sort_numbers",
        "inputs": [
          {
            "args": "('three one five',)",
            "kwargs": "{}"
          },
          {
            "args": "('one two three',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine eight seven',)",
            "kwargs": "{}"
          },
          {
            "args": "('four zero nine two',)",
            "kwargs": "{}"
          },
          {
            "args": "('two five nine',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine five two',)",
            "kwargs": "{}"
          },
          {
            "args": "('four zero eight',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine eight seven six',)",
            "kwargs": "{}"
          },
          {
            "args": "('five',)",
            "kwargs": "{}"
          },
          {
            "args": "('seven two nine four one three eight five six',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/2",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "truncate_number",
        "inputs": [
          {
            "args": "(3.5,)",
            "kwargs": "{}"
          },
          {
            "args": "(5.0,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.123,)",
            "kwargs": "{}"
          },
          {
            "args": "(9.99999999999,)",
            "kwargs": "{}"
          },
          {
            "args": "(12345.678,)",
            "kwargs": "{}"
          },
          {
            "args": "(9.999,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/20",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "find_closest_elements",
        "inputs": [
          {
            "args": "([1.0, 2.0, 3.0, 4.0, 5.0, 2.2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.0, 3.0, 4.0, 5.0, 2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 1.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.0, 7.0, 7.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 12.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.5, 10.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 10.0, 2.0, 1.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.5, 10.6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.1, 1.2, 5.0, 6.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.0, 10.0, 10.1],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/21",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "rescale_to_unit",
        "inputs": [
          {
            "args": "([1.0, 2.0, 3.0, 4.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10.0, 0.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.5, 5.5, 5.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 0.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.7, 7.7, 7.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 20.0, 30.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5.0, 0.0, 5.0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/22",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "filter_integers",
        "inputs": [
          {
            "args": "(['a', 3.14, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 'abc', {}, []],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 3.14, None],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 1.0, None],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 100],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/23",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "strlen",
        "inputs": [
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello World!',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/24",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "largest_divisor",
        "inputs": [
          {
            "args": "(15,)",
            "kwargs": "{}"
          },
          {
            "args": "(17,)",
            "kwargs": "{}"
          },
          {
            "args": "(36,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(16,)",
            "kwargs": "{}"
          },
          {
            "args": "(91,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/25",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "factorize",
        "inputs": [
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(25,)",
            "kwargs": "{}"
          },
          {
            "args": "(70,)",
            "kwargs": "{}"
          },
          {
            "args": "(13,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/26",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "remove_duplicates",
        "inputs": [
          {
            "args": "([1, 2, 3, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 1, 3, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3, 3, 4, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 2, 3, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5, 1, 2, 3],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/27",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "flip_case",
        "inputs": [
          {
            "args": "('Hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('PYTHON PROGRAMMING',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abc123!XyZ',)",
            "kwargs": "{}"
          },
          {
            "args": "('A1b2C!',)",
            "kwargs": "{}"
          },
          {
            "args": "('world',)",
            "kwargs": "{}"
          },
          {
            "args": "('PYTHON',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abc123!',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/28",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "concatenate",
        "inputs": [
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', 'c'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', '', 'world'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', '', 'world', ''],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/29",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "filter_by_prefix",
        "inputs": [
          {
            "args": "([], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['abc', 'bcd', 'cde', 'array'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana', 'cherry'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['cat', 'caterpillar', 'car'], 'c')",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 'world'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['foo', 'foobar', 'foofoo'], 'fo')",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', 'c'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'apricot', 'apply'], 'ap')",
            "kwargs": "{}"
          },
          {
            "args": "(['banana', 'cherry'], 'z')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/3",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "below_zero",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, -4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/30",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "get_positive",
        "inputs": [
          {
            "args": "([-1, 2, -4, 5, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 0, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/31",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_prime",
        "inputs": [
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(101,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          },
          {
            "args": "(13441,)",
            "kwargs": "{}"
          },
          {
            "args": "(61,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(29,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/32",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "find_zero",
        "inputs": [
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-6, 11, -6, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -3, 2],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          "syntax error",
          null,
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1,
          1
        ]
      },
      {
        "task_id": "HumanEval/33",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sort_third",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 3, 4, 8, 9, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 1, 2, 50, 3, 6, 200],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 11, 12, 20, 21, 30, 31, 32, 40],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30, 40, 50, 60],)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 1, 2, 50, 3, 4, 200],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/34",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "unique",
        "inputs": [
          {
            "args": "([5, 3, 5, 2, 3, 3, 9, 0, 123],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/35",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "max_element",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -1, -20],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -1],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/36",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fizz_buzz",
        "inputs": [
          {
            "args": "(50,)",
            "kwargs": "{}"
          },
          {
            "args": "(78,)",
            "kwargs": "{}"
          },
          {
            "args": "(79,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          },
          {
            "args": "(24,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/37",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sort_even",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 50, 2, 5, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 2, 3, 8, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([99],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 50, 4, 20, 6],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/38",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "decode_cyclic",
        "inputs": [],
        "skipped_calls": 13,
        "errors": [
          "no extractable inputs",
          "no extractable inputs",
          "no extractable inputs"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/39",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "prime_fib",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/4",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "mean_absolute_deviation",
        "inputs": [
          {
            "args": "([1.0, 2.0, 3.0, 4.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0, 5.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 3.0, 7.0, 9.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.5, 5.5, 5.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1.0, 0.0, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 10.0, 10.0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/40",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "triples_sum_to_zero",
        "inputs": [
          {
            "args": "([1, 3, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, -2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, -5, 3, 9, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 1],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/41",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "car_race_collision",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/42",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "incr_list",
        "inputs": [
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 3, 5, 2, 3, 3, 9, 0, 123],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/43",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "pairs_sum_to_zero",
        "inputs": [
          {
            "args": "([1, 3, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, -2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, -5, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -1, 2, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, -8],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/44",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "change_base",
        "inputs": [
          {
            "args": "(8, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/45",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "triangle_area",
        "inputs": [
          {
            "args": "(5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(7.5, 2.0)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/46",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fib4",
        "inputs": [
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/47",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "median",
        "inputs": [
          {
            "args": "([3, 1, 2, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 4, 6, 1000, 10, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, 0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2, 3],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1,
          1
        ]
      },
      {
        "task_id": "HumanEval/48",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_palindrome",
        "inputs": [
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('aba',)",
            "kwargs": "{}"
          },
          {
            "args": "('aaaaa',)",
            "kwargs": "{}"
          },
          {
            "args": "('zbcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('abba',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          "syntax error",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/49",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "modp",
        "inputs": [
          {
            "args": "(3, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1101, 101)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 101)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 11)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 101)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/5",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "intersperse",
        "inputs": [
          {
            "args": "([], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([10], 99)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1], -5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/50",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "decode_shift",
        "inputs": [],
        "skipped_calls": 9,
        "errors": [
          "no extractable inputs",
          "no extractable inputs",
          "no extractable inputs"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/51",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "remove_vowels",
        "inputs": [
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdef\\nghijklm',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdef',)",
            "kwargs": "{}"
          },
          {
            "args": "('aaaaa',)",
            "kwargs": "{}"
          },
          {
            "args": "('aaBAA',)",
            "kwargs": "{}"
          },
          {
            "args": "('zbcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello World 123!',)",
            "kwargs": "{}"
          },
          {
            "args": "('AEIOUaeiou',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/52",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "below_threshold",
        "inputs": [
          {
            "args": "([1, 2, 4, 10], 100)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 20, 4, 10], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([], 5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/53",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "add",
        "inputs": [
          {
            "args": "(2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(10, -4)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/54",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "same_chars",
        "inputs": [
          {
            "args": "('eabcdzzzz', 'dddzzzzzzzddeddabc')",
            "kwargs": "{}"
          },
          {
            "args": "('abcd', 'dddddddabc')",
            "kwargs": "{}"
          },
          {
            "args": "('dddddddabc', 'abcd')",
            "kwargs": "{}"
          },
          {
            "args": "('eabcd', 'dddddddabc')",
            "kwargs": "{}"
          },
          {
            "args": "('abcd', 'dddddddabce')",
            "kwargs": "{}"
          },
          {
            "args": "('eabcdzzzz', 'dddzzzzzzzddddabc')",
            "kwargs": "{}"
          },
          {
            "args": "('', '')",
            "kwargs": "{}"
          },
          {
            "args": "('a', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('a', 'b')",
            "kwargs": "{}"
          },
          {
            "args": "('aa', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abd')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'cba')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/55",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fib",
        "inputs": [
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/56",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "correct_bracketing",
        "inputs": [
          {
            "args": "('<',)",
            "kwargs": "{}"
          },
          {
            "args": "('<>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<<><>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('><<>',)",
            "kwargs": "{}"
          },
          {
            "args": "('>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('<<<',)",
            "kwargs": "{}"
          },
          {
            "args": "('<>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<><><>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<<>',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/57",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "monotonic",
        "inputs": [
          {
            "args": "([1, 2, 4, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 20, 4, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 0, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 4, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 2, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/58",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "common",
        "inputs": [
          {
            "args": "([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])",
            "kwargs": "{}"
          },
          {
            "args": "([5, 3, 2, 8], [3, 2])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], [3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([], [1, 2])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], [])",
            "kwargs": "{}"
          },
          {
            "args": "([], [])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [4, 5, 6])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2], [2, 1, 1])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2], [1, 2, 2])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/59",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "largest_prime_factor",
        "inputs": [
          {
            "args": "(13195,)",
            "kwargs": "{}"
          },
          {
            "args": "(2048,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(99,)",
            "kwargs": "{}"
          },
          {
            "args": "(32,)",
            "kwargs": "{}"
          },
          {
            "args": "(4199,)",
            "kwargs": "{}"
          },
          {
            "args": "(343,)",
            "kwargs": "{}"
          },
          {
            "args": "(999999,)",
            "kwargs": "{}"
          },
          {
            "args": "(221,)",
            "kwargs": "{}"
          },
          {
            "args": "(121,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/6",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "parse_nested_parens",
        "inputs": [
          {
            "args": "('(()()) ((())) () ((())()())',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('() () ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('((((()))))',)",
            "kwargs": "{}"
          },
          {
            "args": "('() ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()())) (()())',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/60",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sum_to_n",
        "inputs": [
          {
            "args": "(30,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/61",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "correct_bracketing",
        "inputs": [
          {
            "args": "('(',)",
            "kwargs": "{}"
          },
          {
            "args": "('()',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()())',)",
            "kwargs": "{}"
          },
          {
            "args": "(')(()',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "(')))',)",
            "kwargs": "{}"
          },
          {
            "args": "('(((',)",
            "kwargs": "{}"
          },
          {
            "args": "('()(())',)",
            "kwargs": "{}"
          },
          {
            "args": "('())(()',)",
            "kwargs": "{}"
          },
          {
            "args": "('()(',)",
            "kwargs": "{}"
          },
          {
            "args": "('())',)",
            "kwargs": "{}"
          },
          {
            "args": "('()()',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/62",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "derivative",
        "inputs": [
          {
            "args": "([3, 1, 2, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/63",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fibfib",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/64",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "vowels_count",
        "inputs": [
          {
            "args": "('abcde',)",
            "kwargs": "{}"
          },
          {
            "args": "('ACEDY',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythmY',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythmy',)",
            "kwargs": "{}"
          },
          {
            "args": "('mystery',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythm',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('happyY',)",
            "kwargs": "{}"
          },
          {
            "args": "('AEIOUaeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythmth',)",
            "kwargs": "{}"
          },
          {
            "args": "('happy',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythmz',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/65",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "circular_shift",
        "inputs": [
          {
            "args": "(12, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(1234, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(567, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(12345, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(987, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 1)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/66",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "digitSum",
        "inputs": [
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('abAB',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcCd',)",
            "kwargs": "{}"
          },
          {
            "args": "('helloE',)",
            "kwargs": "{}"
          },
          {
            "args": "('woArBld',)",
            "kwargs": "{}"
          },
          {
            "args": "('aAaaaXa',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/67",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "fruit_distribution",
        "inputs": [
          {
            "args": "('5 apples and 6 oranges', 19)",
            "kwargs": "{}"
          },
          {
            "args": "('0 apples and 1 oranges', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('2 apples and 3 oranges', 100)",
            "kwargs": "{}"
          },
          {
            "args": "('100 apples and 1 oranges', 120)",
            "kwargs": "{}"
          },
          {
            "args": "('0 apples and 0 oranges', 50)",
            "kwargs": "{}"
          },
          {
            "args": "('10 apples and 10 oranges', 30)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/68",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "pluck",
        "inputs": [
          {
            "args": "([4, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0, 3, 0, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 0, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 7, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([6, 4, 4, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 6, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 0, 5],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/69",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "search",
        "inputs": [
          {
            "args": "([4, 1, 2, 2, 3, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2, 3, 3, 3, 4, 4, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 4, 4, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 3, 3, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/7",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "filter_by_substring",
        "inputs": [
          {
            "args": "([], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['abc', 'bacd', 'cde', 'array'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana', 'cherry'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 'world'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 'world', 'python'], 'o')",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/70",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "strange_sort_list",
        "inputs": [
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 8, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([8, 1, 8, 3],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/71",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "triangle_area",
        "inputs": [
          {
            "args": "(3, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 7, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 2)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/72",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "will_it_fly",
        "inputs": [
          {
            "args": "([1, 2], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 2, 3], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 2, 3], 9)",
            "kwargs": "{}"
          },
          {
            "args": "([3], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 2], 4)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/73",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "smallest_change",
        "inputs": [
          {
            "args": "([1, 2, 3, 5, 4, 7, 9, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 3, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/74",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "total_match",
        "inputs": [
          {
            "args": "([], [])",
            "kwargs": "{}"
          },
          {
            "args": "(['hi', 'admin'], ['hI', 'Hi'])",
            "kwargs": "{}"
          },
          {
            "args": "(['hi', 'admin'], ['hi', 'hi', 'admin', 'project'])",
            "kwargs": "{}"
          },
          {
            "args": "(['hi', 'admin'], ['hI', 'hi', 'hi'])",
            "kwargs": "{}"
          },
          {
            "args": "(['4'], ['1', '2', '3', '4', '5'])",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b'], ['c', 'd'])",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/75",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_multiply_prime",
        "inputs": [
          {
            "args": "(30,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(32,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(16,)",
            "kwargs": "{}"
          },
          {
            "args": "(78,)",
            "kwargs": "{}"
          },
          {
            "args": "(24,)",
            "kwargs": "{}"
          },
          {
            "args": "(42,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(98,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/76",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_simple_power",
        "inputs": [
          {
            "args": "(1, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(9, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(64, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(256, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 3)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1,
          1
        ]
      },
      {
        "task_id": "HumanEval/77",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "iscube",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(-1,)",
            "kwargs": "{}"
          },
          {
            "args": "(64,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(180,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(27,)",
            "kwargs": "{}"
          },
          {
            "args": "(125,)",
            "kwargs": "{}"
          },
          {
            "args": "(-8,)",
            "kwargs": "{}"
          },
          {
            "args": "(-27,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(1000,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/78",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "hex_key",
        "inputs": [
          {
            "args": "('AB',)",
            "kwargs": "{}"
          },
          {
            "args": "('1077E',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABED1A33',)",
            "kwargs": "{}"
          },
          {
            "args": "('123456789ABCDEF0',)",
            "kwargs": "{}"
          },
          {
            "args": "('2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/79",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "decimal_to_binary",
        "inputs": [
          {
            "args": "(15,)",
            "kwargs": "{}"
          },
          {
            "args": "(32,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/8",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sum_product",
        "inputs": [
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 0, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 0, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 5],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/80",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_happy",
        "inputs": [
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('adb',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyy',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('aabb',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcded',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcabc',)",
            "kwargs": "{}"
          },
          {
            "args": "('abccde',)",
            "kwargs": "{}"
          },
          {
            "args": "('aa',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcde',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdda',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/81",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "numerical_letter_grade",
        "inputs": [
          {
            "args": "([4.0, 3.0, 1.7, 2.0, 3.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.7, 3.3, 3.0, 2.7, 2.3, 2.0, 1.7, 1.3, 1.0, 0.7, 0.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([4.0, 3, 1.7, 2, 3.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([4.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.3],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([2.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2.3],)",
            "kwargs": "{}"
          },
          {
            "args": "([2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.6, 0.0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/82",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "prime_length",
        "inputs": [
          {
            "args": "('Hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdcba',)",
            "kwargs": "{}"
          },
          {
            "args": "('kittens',)",
            "kwargs": "{}"
          },
          {
            "args": "('orange',)",
            "kwargs": "{}"
          },
          {
            "args": "('ab',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('hi',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/83",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "starts_one_ends",
        "inputs": [
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/84",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "solve",
        "inputs": [
          {
            "args": "(1000,)",
            "kwargs": "{}"
          },
          {
            "args": "(150,)",
            "kwargs": "{}"
          },
          {
            "args": "(147,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(9999,)",
            "kwargs": "{}"
          },
          {
            "args": "(99,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/85",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "add",
        "inputs": [
          {
            "args": "([4, 2, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 20, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([100],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 7, 6],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/86",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "anti_shuffle",
        "inputs": [
          {
            "args": "('Hi',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello World',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b ',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello World!!!',)",
            "kwargs": "{}"
          },
          {
            "args": "('a  b',)",
            "kwargs": "{}"
          },
          {
            "args": "('  a  b ',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/87",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "get_row",
        "inputs": [
          {
            "args": "([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[], [1], [1, 2, 3]], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([[5, 5, 1]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 9)",
            "kwargs": "{}"
          },
          {
            "args": "([[5, 5, 5]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[5, 1, 5]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[10], [1, 10]], 10)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/88",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "sort_array",
        "inputs": [
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 3, 0, 1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 3, 0, 1, 5, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 5, 4, 2],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/89",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "encrypt",
        "inputs": [
          {
            "args": "('hi',)",
            "kwargs": "{}"
          },
          {
            "args": "('asdfghjkl',)",
            "kwargs": "{}"
          },
          {
            "args": "('gf',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          },
          {
            "args": "('hi!',)",
            "kwargs": "{}"
          },
          {
            "args": "('et',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hi!',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/9",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "rolling_max",
        "inputs": [
          {
            "args": "([1, 2, 3, 2, 3, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          "execution error or missing result",
          null
        ],
        "majority": [
          true,
          false,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/90",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "next_smallest",
        "inputs": [
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 4, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 5],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/91",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "is_bored",
        "inputs": [
          {
            "args": "('Hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('The sky is blue. The sun is shining. I love this weather',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am bored! I feel tired? I wonder why.',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am fine! ',)",
            "kwargs": "{}"
          },
          {
            "args": "('i think this is wrong.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am happy! What about you? I feel great. Stop.',)",
            "kwargs": "{}"
          },
          {
            "args": "('i am sad.',)",
            "kwargs": "{}"
          },
          {
            "args": "('.?!',)",
            "kwargs": "{}"
          },
          {
            "args": "('I!',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am tired! What is this? I think so. He left.',)",
            "kwargs": "{}"
          },
          {
            "args": "('. I am here!',)",
            "kwargs": "{}"
          },
          {
            "args": "('Sentence one.   I wonder why?',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/92",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "any_int",
        "inputs": [
          {
            "args": "(5, 2, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(3, -2, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(3.6, -2.2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5, 5)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/93",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "encode",
        "inputs": [
          {
            "args": "('test',)",
            "kwargs": "{}"
          },
          {
            "args": "('This is a message',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiouAEIOU',)",
            "kwargs": "{}"
          },
          {
            "args": "('Apple',)",
            "kwargs": "{}"
          },
          {
            "args": "('AEIOU',)",
            "kwargs": "{}"
          },
          {
            "args": "('PYTHON',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          null
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          1
        ]
      },
      {
        "task_id": "HumanEval/94",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "skjkasdkd",
        "inputs": [
          {
            "args": "([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 81, 12, 3, 1, 21],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 8, 1, 2, 1, 7],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          null,
          null
        ],
        "majority": [
          false,
          true,
          true
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/95",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "check_dict_case",
        "inputs": [
          {
            "args": "({'a': 'apple', 'b': 'banana'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'a': 'apple', 'A': 'banana', 'B': 'banana'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'a': 'apple', 8: 'banana'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'Name': 'John', 'Age': '36', 'City': 'Houston'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'STATE': 'NC', 'ZIP': '12345'},)",
            "kwargs": "{}"
          },
          {
            "args": "({},)",
            "kwargs": "{}"
          },
          {
            "args": "({'single'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'SINGLE'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'A1B': 'x'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'onlyone': 1},)",
            "kwargs": "{}"
          },
          {
            "args": "({'ONLYONE': 1},)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "execution error or missing result",
          "execution error or missing result",
          "execution error or missing result"
        ],
        "majority": [
          false,
          false,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": []
      },
      {
        "task_id": "HumanEval/96",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "count_up_to",
        "inputs": [
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(20,)",
            "kwargs": "{}"
          },
          {
            "args": "(18,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      },
      {
        "task_id": "HumanEval/97",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "multiply",
        "inputs": [
          {
            "args": "(148, 412)",
            "kwargs": "{}"
          },
          {
            "args": "(19, 28)",
            "kwargs": "{}"
          },
          {
            "args": "(2020, 1851)",
            "kwargs": "{}"
          },
          {
            "args": "(14, -15)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, -37)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, -33)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 0)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/98",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "count_upper",
        "inputs": [
          {
            "args": "('aBCdEf',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdefg',)",
            "kwargs": "{}"
          },
          {
            "args": "('dBBE',)",
            "kwargs": "{}"
          },
          {
            "args": "('AbEdI',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('AxEyIz',)",
            "kwargs": "{}"
          },
          {
            "args": "('AxEyI',)",
            "kwargs": "{}"
          },
          {
            "args": "('aAbE',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          "execution error or missing result"
        ],
        "majority": [
          true,
          true,
          false
        ],
        "unanimous": [
          false,
          false,
          false
        ],
        "group_sizes": [
          2
        ]
      },
      {
        "task_id": "HumanEval/99",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "closest_integer",
        "inputs": [
          {
            "args": "('10',)",
            "kwargs": "{}"
          },
          {
            "args": "('15.3',)",
            "kwargs": "{}"
          },
          {
            "args": "('15.7',)",
            "kwargs": "{}"
          },
          {
            "args": "('14.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-14.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-15.3',)",
            "kwargs": "{}"
          },
          {
            "args": "('-15.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('0.4',)",
            "kwargs": "{}"
          },
          {
            "args": "('0.6',)",
            "kwargs": "{}"
          },
          {
            "args": "('-14.4',)",
            "kwargs": "{}"
          },
          {
            "args": "('-10',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          null,
          null,
          null
        ],
        "majority": [
          true,
          true,
          true
        ],
        "unanimous": [
          true,
          true,
          true
        ],
        "group_sizes": [
          3
        ]
      }
    ]
  }
}
