{
  "runs2\\gemma-4-e2b-it": {
    "majority": {
      "n": 492,
      "accepted": 310,
      "correct_accepted": 284,
      "false_accepted": 26,
      "yield_per_100": 57.72357723577236,
      "false_accepts_per_100": 5.284552845528455,
      "precision": 0.9161290322580645
    },
    "all_seeds_agree": {
      "n": 492,
      "accepted": 222,
      "correct_accepted": 209,
      "false_accepted": 13,
      "yield_per_100": 42.479674796747965,
      "false_accepts_per_100": 2.6422764227642275,
      "precision": 0.9414414414414415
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
            "args": "([1.0, 1.2, 1.4], 0.2)",
            "kwargs": "{}"
          },
          {
            "args": "([], 0.1)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0], 0.1)",
            "kwargs": "{}"
          },
          {
            "args": "([], 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.5], 0.5)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.5], 0.49)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.5, 2.0], 0.5)",
            "kwargs": "{}"
          },
          {
            "args": "([-1.0, -1.1], 0.2)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.49], 0.5)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0], 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.299], 0.3)",
            "kwargs": "{}"
          },
          {
            "args": "([4.5, 4.5], 0.001)",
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
          2,
          1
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
            "args": "('(()())',)",
            "kwargs": "{}"
          },
          {
            "args": "('()(())',)",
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
            "args": "('(())()',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('( ( ( ) ) ) ( ( ) )',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ( ( ) ( ) ) ( ( ( ) ) ) ',)",
            "kwargs": "{}"
          },
          {
            "args": "('()',)",
            "kwargs": "{}"
          },
          {
            "args": "('()()',)",
            "kwargs": "{}"
          },
          {
            "args": "('( ( ) (()) )',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))()(())',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ( ( ) ) ( ) ',)",
            "kwargs": "{}"
          },
          {
            "args": "('()()()',)",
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
            "args": "('aba',)",
            "kwargs": "{}"
          },
          {
            "args": "('race',)",
            "kwargs": "{}"
          },
          {
            "args": "('racecar',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('abac',)",
            "kwargs": "{}"
          },
          {
            "args": "('aabba',)",
            "kwargs": "{}"
          },
          {
            "args": "('level',)",
            "kwargs": "{}"
          },
          {
            "args": "('abab',)",
            "kwargs": "{}"
          },
          {
            "args": "('aabbaa',)",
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
            "args": "('Hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('  Start, middle  end ',)",
            "kwargs": "{}"
          },
          {
            "args": "('word1 word2 word3',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello, world! How are you?',)",
            "kwargs": "{}"
          },
          {
            "args": "(' leading space and trailing ',)",
            "kwargs": "{}"
          },
          {
            "args": "('multiple   spaces here',)",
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
            "args": "('  leading space, multiple  spaces here ',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello, world  this is a test',)",
            "kwargs": "{}"
          },
          {
            "args": "('  start end  ',)",
            "kwargs": "{}"
          },
          {
            "args": "(', word1, word2, word3 ,',)",
            "kwargs": "{}"
          },
          {
            "args": "('Word1,  Word2   Word3',)",
            "kwargs": "{}"
          },
          {
            "args": "('Hello, world! how are you?',)",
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
            "args": "(13, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(14, 14)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 14)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 14)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 11)",
            "kwargs": "{}"
          },
          {
            "args": "(11, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 16)",
            "kwargs": "{}"
          },
          {
            "args": "(11, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 15)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 100)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 20)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(8, 9)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1)",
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
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 4)",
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
            "args": "([13, 57, 911],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 57, 911, 35],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7, 9],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 46, 80, 24],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 25, 47, 89],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([111, 333],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 135, 971],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 40, 68],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 33, 57],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 40, 88],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 11, 55],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 57, 999],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 21, 5, 43],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 55, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([15, 1422, 33],)",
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
            "args": "([10, 11, 0, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 10, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 1, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 9, 1, 9],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 0, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 1, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 3, 1],)",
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
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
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
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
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
            "args": "([0, -5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "([3, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 5, 1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 2, 3, 4, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 3, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 3, 4, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 3, 4, 5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 1, 2, 4, 5],)",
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
            "args": "('111', '111')",
            "kwargs": "{}"
          },
          {
            "args": "('0101', '1010')",
            "kwargs": "{}"
          },
          {
            "args": "('', '')",
            "kwargs": "{}"
          },
          {
            "args": "('000', '000')",
            "kwargs": "{}"
          },
          {
            "args": "('1010', '0101')",
            "kwargs": "{}"
          },
          {
            "args": "('0', '1')",
            "kwargs": "{}"
          },
          {
            "args": "('1', '0')",
            "kwargs": "{}"
          },
          {
            "args": "('1110', '1110')",
            "kwargs": "{}"
          },
          {
            "args": "('10101', '11')",
            "kwargs": "{}"
          },
          {
            "args": "('101', '101')",
            "kwargs": "{}"
          },
          {
            "args": "('1010', '1010')",
            "kwargs": "{}"
          },
          {
            "args": "('000', '111')",
            "kwargs": "{}"
          },
          {
            "args": "('111', '000')",
            "kwargs": "{}"
          },
          {
            "args": "('101', '010')",
            "kwargs": "{}"
          },
          {
            "args": "('101', '')",
            "kwargs": "{}"
          },
          {
            "args": "('', '101')",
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
            "args": "([1, 2, 3, 4], [1, 2, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], [1, 5, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [2, 1, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4], [1, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6], [1, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 4], [2, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 4], [2, 5, 6])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [1, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [1, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [2])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6], [1, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6], [1, 3, 5, 7])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [1, 3, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [4, 5, 6])",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8], [1, 3, 5, 7])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [1, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([1], [2])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5], [7, 9, 11])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3], [5, 7])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 4], [3, 5, 6])",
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
            "args": "('x',)",
            "kwargs": "{}"
          },
          {
            "args": "('z z z',)",
            "kwargs": "{}"
          },
          {
            "args": "('a  b',)",
            "kwargs": "{}"
          },
          {
            "args": "(' a  b b ',)",
            "kwargs": "{}"
          },
          {
            "args": "('x x x',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          },
          {
            "args": "('x y z',)",
            "kwargs": "{}"
          },
          {
            "args": "('  ',)",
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
            "args": "('racecar', 'r')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', 'o')",
            "kwargs": "{}"
          },
          {
            "args": "('', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou', 'aeiou')",
            "kwargs": "{}"
          },
          {
            "args": "('xyz', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('aba', 'b')",
            "kwargs": "{}"
          },
          {
            "args": "('level', 'l')",
            "kwargs": "{}"
          },
          {
            "args": "('abacaba', 'c')",
            "kwargs": "{}"
          },
          {
            "args": "('abacaba', 'a')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('xyz', 'pqr')",
            "kwargs": "{}"
          },
          {
            "args": "('programming', 'g')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', 'z')",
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
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['24680'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['3'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['11111111'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['13579'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['0000'],)",
            "kwargs": "{}"
          },
          {
            "args": "([''],)",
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
            "args": "([5, -10, 2, -3, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 1, -2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -2, 8, -10, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -5, 2, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -10, 2, -8, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -5, 3, -8, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -8, 2, -10, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 5, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([-50],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -10, 3, -2, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 2, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 1, -3, 4],)",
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
            "args": "([[1, 1, 1, 1]], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([[1]], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1, 1]], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1], [1, 1]], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 0, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1]], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 1]], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 0, 1, 1]], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([[0, 1, 0], [0, 0, 0]], 1)",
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
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 3, 15],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1024],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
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
            "args": "('', 2)",
            "kwargs": "{}"
          },
          {
            "args": "('Mary had a little lamb', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('', 5)",
            "kwargs": "{}"
          },
          {
            "args": "('a b', 0)",
            "kwargs": "{}"
          },
          {
            "args": "('a b', 10)",
            "kwargs": "{}"
          },
          {
            "args": "('   ', 1)",
            "kwargs": "{}"
          },
          {
            "args": "('', 1)",
            "kwargs": "{}"
          },
          {
            "args": "('   ', 0)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c', 5)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c', 0)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou', 3)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c', 10)",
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
            "args": "('aeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('bcdf',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythm',)",
            "kwargs": "{}"
          },
          {
            "args": "('bad',)",
            "kwargs": "{}"
          },
          {
            "args": "('fUlL',)",
            "kwargs": "{}"
          },
          {
            "args": "('bcv',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple',)",
            "kwargs": "{}"
          },
          {
            "args": "('about',)",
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
            "args": "(['()', '()'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(', '('],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "([')', '('],)",
            "kwargs": "{}"
          },
          {
            "args": "(['((', '))'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['))', '(('],)",
            "kwargs": "{}"
          },
          {
            "args": "([')(', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(((', '))'],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([')', ')', ')'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['(', '(', ')', ')'],)",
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
            "args": "(['long', 'shorter', 'longer'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['longer', 'shorter', 'longer'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'grape', 'fig'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['test'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', 'a', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana', 'cherry'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['abc', 'xyz', 'def'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['short', 'longer_string', 'medium'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['cat', 'dog', 'bird'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['x', '', 'yyy', 'z'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['x', 'y', 'z'],)",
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
            "args": "([1, 2, 3], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -10, -2], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, 1, 20], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, -2, 0], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -1, -8, -2], 3)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 17,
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
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([4],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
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
            "args": "([2, 1, 4, 3, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([8],)",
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
            "args": "([10, 99, 1, 50], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 200, 300, 400], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 5, 6, 7], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 50, 99], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 100, 5, 6], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 55, 99, 1], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 101, 200, 300], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([123, 456, 789], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 11, 5], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10, 20, 100], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([9999], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([5], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([123, 456, 7, 8], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 101, 200], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([12, 34, 5, 6], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([50, 1, 100], 1)",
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
            "args": "(6,)",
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
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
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
            "args": "('02-29-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-30-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('13-01-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('03/11/2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('03-11-2000 ',)",
            "kwargs": "{}"
          },
          {
            "args": "('00-15-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('01-31-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('01-32-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-30-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-31-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-29-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-30-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-29-2024',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-31-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('06-30-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('06-31-2020',)",
            "kwargs": "{}"
          },
          {
            "args": "('00-01-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-29-2023',)",
            "kwargs": "{}"
          },
          {
            "args": "('02-28-2023',)",
            "kwargs": "{}"
          },
          {
            "args": "('13-01-2023',)",
            "kwargs": "{}"
          },
          {
            "args": "('01-00-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-31-2000',)",
            "kwargs": "{}"
          },
          {
            "args": "('04-00-2000',)",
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
            "args": "('ace',)",
            "kwargs": "{}"
          },
          {
            "args": "('bdf',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abcdef',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBcDeF',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABCDEF',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBcDe',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABC',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcd',)",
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
            "args": "([5],)",
            "kwargs": "{}"
          },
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
            "args": "([1, 2, 3, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2, 4, 5, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5],)",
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
            "args": "((1, 6), (3, 8))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 2), (3, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 3), (2, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 5), (3, 7))",
            "kwargs": "{}"
          },
          {
            "args": "((0, 3), (1, 4))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 6), (3, 7))",
            "kwargs": "{}"
          },
          {
            "args": "((5, 7), (7, 9))",
            "kwargs": "{}"
          },
          {
            "args": "((1, 5), (2, 6))",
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
            "args": "([-1, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -2],)",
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
            "args": "([[10, 20], [30, 40]], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([[10]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5)",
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
            "args": "(100, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, 18)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(-25, -15)",
            "kwargs": "{}"
          },
          {
            "args": "(17, 19)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(-18, 12)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(-6, 9)",
            "kwargs": "{}"
          },
          {
            "args": "(-12, -18)",
            "kwargs": "{}"
          },
          {
            "args": "(18, -12)",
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
        "inputs": [
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
        "errors": [
          null,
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
          1,
          1
        ]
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
            "args": "(2468,)",
            "kwargs": "{}"
          },
          {
            "args": "(137,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(1357,)",
            "kwargs": "{}"
          },
          {
            "args": "(12345,)",
            "kwargs": "{}"
          },
          {
            "args": "(103,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(8246,)",
            "kwargs": "{}"
          },
          {
            "args": "(913,)",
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
            "args": "('[[]][',)",
            "kwargs": "{}"
          },
          {
            "args": "('[[[]]]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[[[',)",
            "kwargs": "{}"
          },
          {
            "args": "('[]]]',)",
            "kwargs": "{}"
          },
          {
            "args": "('[] []',)",
            "kwargs": "{}"
          },
          {
            "args": "(']',)",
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
          2,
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
            "args": "([1.4, 4.2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2.4, 1, 1],)",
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
            "args": "([-1.1, -2.9],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-3.1, -1.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-0.1, 0, -0.5],)",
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
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('word',)",
            "kwargs": "{}"
          },
          {
            "args": "('word!',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello!',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello1',)",
            "kwargs": "{}"
          },
          {
            "args": "('test ',)",
            "kwargs": "{}"
          },
          {
            "args": "('test1',)",
            "kwargs": "{}"
          },
          {
            "args": "('test!',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ',)",
            "kwargs": "{}"
          },
          {
            "args": "('word.',)",
            "kwargs": "{}"
          },
          {
            "args": "('word a',)",
            "kwargs": "{}"
          },
          {
            "args": "('test aB',)",
            "kwargs": "{}"
          },
          {
            "args": "('test 1',)",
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
            "args": "([3, 1, 5, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 2, 4, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 1, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1],)",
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
            "args": "([1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 10, 100],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 2, 3],)",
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
            "args": "([-5, -1, -10, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, 0, 1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-100],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 5, -2, 8, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 10, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, 1, 3, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, -8, 1, 10, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -2, -8],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 10, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -2, 5, 1, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 2, 10],)",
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
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "('1.0', 1.0)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5)",
            "kwargs": "{}"
          },
          {
            "args": "('1', '10')",
            "kwargs": "{}"
          },
          {
            "args": "(3.14, '3.1')",
            "kwargs": "{}"
          },
          {
            "args": "(10.5, 10)",
            "kwargs": "{}"
          },
          {
            "args": "('1.5', 1.4)",
            "kwargs": "{}"
          },
          {
            "args": "(5.0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "('3.14', '3.14159')",
            "kwargs": "{}"
          },
          {
            "args": "('1.0', '1.0')",
            "kwargs": "{}"
          },
          {
            "args": "(0, -0.0)",
            "kwargs": "{}"
          },
          {
            "args": "(10.5, 5.0)",
            "kwargs": "{}"
          },
          {
            "args": "('100', '99')",
            "kwargs": "{}"
          },
          {
            "args": "(3.14, 3.14)",
            "kwargs": "{}"
          },
          {
            "args": "('10', '10')",
            "kwargs": "{}"
          },
          {
            "args": "('2.0', 2)",
            "kwargs": "{}"
          },
          {
            "args": "(3.14, '3.14')",
            "kwargs": "{}"
          },
          {
            "args": "('10', '5.5')",
            "kwargs": "{}"
          },
          {
            "args": "('10,0', '9.9')",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5.0001)",
            "kwargs": "{}"
          },
          {
            "args": "(3.14, 3)",
            "kwargs": "{}"
          },
          {
            "args": "('1.5', '1.4')",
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
            "args": "(10,)",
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
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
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
            "args": "('x',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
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
            "args": "('aaaa',)",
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
            "args": "('A    B',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('A     B',)",
            "kwargs": "{}"
          },
          {
            "args": "('A  B   C',)",
            "kwargs": "{}"
          },
          {
            "args": "('   Start',)",
            "kwargs": "{}"
          },
          {
            "args": "('    ',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('a  b',)",
            "kwargs": "{}"
          },
          {
            "args": "('a   b',)",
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
          false,
          true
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
            "args": "('test.log',)",
            "kwargs": "{}"
          },
          {
            "args": "('a.b.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('file1.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('a1b2c3.exe',)",
            "kwargs": "{}"
          },
          {
            "args": "('file1234.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('123file.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('filename',)",
            "kwargs": "{}"
          },
          {
            "args": "('file.tar.gz',)",
            "kwargs": "{}"
          },
          {
            "args": "('_file.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('file.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('example.txt.bak',)",
            "kwargs": "{}"
          },
          {
            "args": "('1example.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('example.log',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc123.exe',)",
            "kwargs": "{}"
          },
          {
            "args": "('a.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('a1b2c3d4.txt',)",
            "kwargs": "{}"
          },
          {
            "args": "('a1b2c.dll',)",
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
            "args": "([1, 1, 1, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30, 40],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, -4, -6, -8],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 5,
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
            "args": "('a b cde fghij',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b',)",
            "kwargs": "{}"
          },
          {
            "args": "('a is test',)",
            "kwargs": "{}"
          },
          {
            "args": "('two three',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('hi is longer word',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple banana cherry',)",
            "kwargs": "{}"
          },
          {
            "args": "('word1 word2 word3',)",
            "kwargs": "{}"
          },
          {
            "args": "('one two three four',)",
            "kwargs": "{}"
          },
          {
            "args": "('hi hello world',)",
            "kwargs": "{}"
          },
          {
            "args": "('apple',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b cde',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c d',)",
            "kwargs": "{}"
          },
          {
            "args": "('aa bb cc',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc def ghi',)",
            "kwargs": "{}"
          },
          {
            "args": "('a bb ccc dddd',)",
            "kwargs": "{}"
          },
          {
            "args": "('programming',)",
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
            "args": "('1/2', '2/1')",
            "kwargs": "{}"
          },
          {
            "args": "('1/3', '1/1')",
            "kwargs": "{}"
          },
          {
            "args": "('3/4', '8/1')",
            "kwargs": "{}"
          },
          {
            "args": "('1/3', '2/1')",
            "kwargs": "{}"
          },
          {
            "args": "('3/4', '4/3')",
            "kwargs": "{}"
          },
          {
            "args": "('1/1', '1/1')",
            "kwargs": "{}"
          },
          {
            "args": "('1/2', '1/3')",
            "kwargs": "{}"
          },
          {
            "args": "('2/3', '3/2')",
            "kwargs": "{}"
          },
          {
            "args": "('4/5', '5/4')",
            "kwargs": "{}"
          },
          {
            "args": "('1/2', '4/1')",
            "kwargs": "{}"
          },
          {
            "args": "('1/2', '3/4')",
            "kwargs": "{}"
          },
          {
            "args": "('3/5', '10/3')",
            "kwargs": "{}"
          },
          {
            "args": "('1/3', '3/1')",
            "kwargs": "{}"
          },
          {
            "args": "('5/1', '2/1')",
            "kwargs": "{}"
          },
          {
            "args": "('100/1', '1/100')",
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
            "args": "([10, 1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([11, -11, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 5, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([11, -11],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -10],)",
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
          2,
          1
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
            "args": "([11, 22, 34, 56],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-135, 109],)",
            "kwargs": "{}"
          },
          {
            "args": "([12, 24, 31, 43],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 11, 13],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 11, 22],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 15],)",
            "kwargs": "{}"
          },
          {
            "args": "([7],)",
            "kwargs": "{}"
          },
          {
            "args": "([-135],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 10, 13],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 25, 37],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 12, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([-73, -15],)",
            "kwargs": "{}"
          },
          {
            "args": "([22, 13],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 12],)",
            "kwargs": "{}"
          },
          {
            "args": "([13, 25, 31],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([13],)",
            "kwargs": "{}"
          },
          {
            "args": "([23],)",
            "kwargs": "{}"
          },
          {
            "args": "([-73],)",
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
        "inputs": [
          {
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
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
            "args": "(2,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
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
            "args": "('Earth', 'Earth')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Pluto')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Mars_Wrong')",
            "kwargs": "{}"
          },
          {
            "args": "('Neptune', 'Jupiter')",
            "kwargs": "{}"
          },
          {
            "args": "('Mercury', 'Neptune')",
            "kwargs": "{}"
          },
          {
            "args": "('MarsX', 'Jupiter')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'MarsX')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Mars_wrong')",
            "kwargs": "{}"
          },
          {
            "args": "('Neptune', 'Mercury')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Neptune')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Pluto')",
            "kwargs": "{}"
          },
          {
            "args": "('Neptune', 'Mars')",
            "kwargs": "{}"
          },
          {
            "args": "('Mercury', 'Venus')",
            "kwargs": "{}"
          },
          {
            "args": "('Mars', 'Mars')",
            "kwargs": "{}"
          },
          {
            "args": "('Mercury', 'Earth')",
            "kwargs": "{}"
          },
          {
            "args": "('Earth', 'Mars')",
            "kwargs": "{}"
          },
          {
            "args": "('Pluto', 'Jupiter')",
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
            "args": "(['b', 'bb', 'ccc', 'dd', 'eee'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['aa', 'bb', 'cc'],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'bbb', 'ccccc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['dabc', 'abcd', 'bcda'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['aa', 'bb', 'ccc', 'dddd', 'ee'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bb', 'ccc', 'dd', 'eeeee', 'ff'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bb', 'aa'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['x', 'yy', 'zzz', 'ww'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['b', 'bb', 'ccc', 'dd', 'ee'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bb', 'aa', 'bb'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bb', 'a', 'bb', 'c'],)",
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
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(-1,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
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
            "args": "(2, 100, 200)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 100, 200)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 100, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 100, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 100, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 10, 20)",
            "kwargs": "{}"
          },
          {
            "args": "(25, 10, 20)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 99, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 99, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 99)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 100, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(13, 999, 1)",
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
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 4, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -3, -4],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.5, 3, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -3, 2, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.5, 3, -5, 7, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -3, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -3, 2, 5, -4],)",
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
            "args": "([10, 20, 30], [1, 2, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30], [10, 20, 30])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1], [5, 5, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30], [10, 25, 30])",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, 0], [0, 0, 0])",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10], [-5, 10])",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0], [0, -1, 1])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], [10, 15])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], [0, 30])",
            "kwargs": "{}"
          },
          {
            "args": "([5, 10], [5, 10])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30, 40], [10, 20, 35, 40])",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10], [-10, 5])",
            "kwargs": "{}"
          },
          {
            "args": "([], [])",
            "kwargs": "{}"
          },
          {
            "args": "([100], [100])",
            "kwargs": "{}"
          },
          {
            "args": "([100], [99])",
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
            "args": "('my_class', ['AA', 'Be', 'CC'])",
            "kwargs": "{}"
          },
          {
            "args": "('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed'])",
            "kwargs": "{}"
          },
          {
            "args": "('Test', ['A1b', 'B2c'])",
            "kwargs": "{}"
          },
          {
            "args": "('EmptyClass', [])",
            "kwargs": "{}"
          },
          {
            "args": "('test', ['Be', 'AA', 'CC'])",
            "kwargs": "{}"
          },
          {
            "args": "('class', ['aBc', 'dEf'])",
            "kwargs": "{}"
          },
          {
            "args": "('c', ['AB', 'BA'])",
            "kwargs": "{}"
          },
          {
            "args": "('c', ['A1B', 'b2c'])",
            "kwargs": "{}"
          },
          {
            "args": "('Class', ['Test1', 'aBcD', 'XY'])",
            "kwargs": "{}"
          },
          {
            "args": "('Test', ['AB', 'XY'])",
            "kwargs": "{}"
          },
          {
            "args": "('test', ['AB', 'cd', 'XY'])",
            "kwargs": "{}"
          },
          {
            "args": "('test', ['aA', 'Bb'])",
            "kwargs": "{}"
          },
          {
            "args": "('class_only', [])",
            "kwargs": "{}"
          },
          {
            "args": "('test_class', ['Test', 'aB', 'BB'])",
            "kwargs": "{}"
          },
          {
            "args": "('empty_class', [])",
            "kwargs": "{}"
          },
          {
            "args": "('test', ['AB', 'ba'])",
            "kwargs": "{}"
          },
          {
            "args": "('ClassA', ['X'])",
            "kwargs": "{}"
          },
          {
            "args": "('TestClass', ['A1B', 'a1b'])",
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
            "args": "('abc', '')",
            "kwargs": "{}"
          },
          {
            "args": "('abcde', 'cdeab')",
            "kwargs": "{}"
          },
          {
            "args": "('', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abcd')",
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
            "args": "(246,)",
            "kwargs": "{}"
          },
          {
            "args": "(-135,)",
            "kwargs": "{}"
          },
          {
            "args": "(-246,)",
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
            "args": "(2468,)",
            "kwargs": "{}"
          },
          {
            "args": "(-201,)",
            "kwargs": "{}"
          },
          {
            "args": "(80,)",
            "kwargs": "{}"
          },
          {
            "args": "(-401,)",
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
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(999,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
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
            "args": "(2, 2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(-3, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(6, 8, 9)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 4, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 3, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 4, 6)",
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
            "args": "(['abc', 'bca', 'cba'],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', '', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['abc', 'xyz'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['cba', 'abc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'a', 'b'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['A', 'b'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['abc', 'bca'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['abc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['bca', 'abc'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['zzza', 'bbbb'],)",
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
            "args": "(5, 0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 1, 100)",
            "kwargs": "{}"
          },
          {
            "args": "(1000, 0, 500)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 0, 0)",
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
            "args": "('AAAA',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBc1bC',)",
            "kwargs": "{}"
          },
          {
            "args": "('AAAAA',)",
            "kwargs": "{}"
          },
          {
            "args": "('  aB',)",
            "kwargs": "{}"
          },
          {
            "args": "('123aA',)",
            "kwargs": "{}"
          },
          {
            "args": "('AaAaA',)",
            "kwargs": "{}"
          },
          {
            "args": "('AaBb',)",
            "kwargs": "{}"
          },
          {
            "args": "('aaaaa',)",
            "kwargs": "{}"
          },
          {
            "args": "('BBBBB',)",
            "kwargs": "{}"
          },
          {
            "args": "('aAbBcC',)",
            "kwargs": "{}"
          },
          {
            "args": "('Z',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('AaA',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBc123a',)",
            "kwargs": "{}"
          },
          {
            "args": "('12345',)",
            "kwargs": "{}"
          },
          {
            "args": "('!@#$%^',)",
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
            "args": "(['//', '**'], [10, 3, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['-', '+'], [10, 4, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['//'], [10, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "(['**'], [2, 3])",
            "kwargs": "{}"
          },
          {
            "args": "(['-'], [10, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['+', '*'], [0, 5, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['//'], [10, 5, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['//', '**', '+'], [10, 3, 2, 1])",
            "kwargs": "{}"
          },
          {
            "args": "(['-', '*'], [100, 10, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['**'], [2, 3, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['+'], [10, 5])",
            "kwargs": "{}"
          },
          {
            "args": "(['*'], [5, 10])",
            "kwargs": "{}"
          },
          {
            "args": "(['-'], [10, 0])",
            "kwargs": "{}"
          },
          {
            "args": "(['**'], [0, 5, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['//'], [10, 3, 1])",
            "kwargs": "{}"
          },
          {
            "args": "(['**', '//'], [10, 2, 3])",
            "kwargs": "{}"
          },
          {
            "args": "(['-', '//'], [20, 4, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['+', '//'], [10, 3, 2])",
            "kwargs": "{}"
          },
          {
            "args": "(['+'], [5, 10])",
            "kwargs": "{}"
          },
          {
            "args": "(['-'], [20, 8])",
            "kwargs": "{}"
          },
          {
            "args": "(['//'], [10, 5])",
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
            "args": "('HeLlO!',)",
            "kwargs": "{}"
          },
          {
            "args": "('123!@#',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyz',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('a1B2c',)",
            "kwargs": "{}"
          },
          {
            "args": "('123',)",
            "kwargs": "{}"
          },
          {
            "args": "('!@#',)",
            "kwargs": "{}"
          },
          {
            "args": "('aB1c',)",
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
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('12345',)",
            "kwargs": "{}"
          },
          {
            "args": "('!@#',)",
            "kwargs": "{}"
          },
          {
            "args": "(' ',)",
            "kwargs": "{}"
          },
          {
            "args": "('This is a longer test string for hashing.',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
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
            "args": "(10, 14)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(11, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 102)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 9)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 20)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "('o o',)",
            "kwargs": "{}"
          },
          {
            "args": "('o| o|',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('o o| .|',)",
            "kwargs": "{}"
          },
          {
            "args": "('o o| .| o| o| .| .| .| .| .| o o',)",
            "kwargs": "{}"
          },
          {
            "args": "('o .| o|',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('o o| .| o| .| .| .| .| o o',)",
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
            "args": "('abcde', 'xyz')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('ab', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('test', 'test')",
            "kwargs": "{}"
          },
          {
            "args": "('abababa', 'aba')",
            "kwargs": "{}"
          },
          {
            "args": "('a', 'aa')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', '')",
            "kwargs": "{}"
          },
          {
            "args": "('a', 'ab')",
            "kwargs": "{}"
          },
          {
            "args": "('short', 'longer')",
            "kwargs": "{}"
          },
          {
            "args": "('abc', 'abcd')",
            "kwargs": "{}"
          },
          {
            "args": "('hello', 'z')",
            "kwargs": "{}"
          },
          {
            "args": "('ababab', 'ab')",
            "kwargs": "{}"
          },
          {
            "args": "('', '')",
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
            "args": "('nine zero two',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine eight seven six five four three two one zero',)",
            "kwargs": "{}"
          },
          {
            "args": "('eight',)",
            "kwargs": "{}"
          },
          {
            "args": "('seven',)",
            "kwargs": "{}"
          },
          {
            "args": "('one three five',)",
            "kwargs": "{}"
          },
          {
            "args": "('zero',)",
            "kwargs": "{}"
          },
          {
            "args": "('one zero',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine nine eight',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine zero two four',)",
            "kwargs": "{}"
          },
          {
            "args": "('eight six one three',)",
            "kwargs": "{}"
          },
          {
            "args": "('five',)",
            "kwargs": "{}"
          },
          {
            "args": "('nine eight seven',)",
            "kwargs": "{}"
          },
          {
            "args": "('five zero three',)",
            "kwargs": "{}"
          },
          {
            "args": "('one one three',)",
            "kwargs": "{}"
          },
          {
            "args": "('zero nine',)",
            "kwargs": "{}"
          },
          {
            "args": "('eight six four one three',)",
            "kwargs": "{}"
          },
          {
            "args": "('four',)",
            "kwargs": "{}"
          },
          {
            "args": "('two zero five one',)",
            "kwargs": "{}"
          },
          {
            "args": "('zero three',)",
            "kwargs": "{}"
          },
          {
            "args": "('three zero',)",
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
            "args": "(10.123,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.001,)",
            "kwargs": "{}"
          },
          {
            "args": "(4.99,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.123,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.99,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.0001,)",
            "kwargs": "{}"
          },
          {
            "args": "(1e-10,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.75,)",
            "kwargs": "{}"
          },
          {
            "args": "(100.999,)",
            "kwargs": "{}"
          },
          {
            "args": "(4.1,)",
            "kwargs": "{}"
          },
          {
            "args": "(10.001,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.999,)",
            "kwargs": "{}"
          },
          {
            "args": "(100.0,)",
            "kwargs": "{}"
          },
          {
            "args": "(3.9999,)",
            "kwargs": "{}"
          },
          {
            "args": "(0.1,)",
            "kwargs": "{}"
          },
          {
            "args": "(10.0,)",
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
            "args": "([10.0, 10.1, 1.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10.0, -5.0, 0.0, 1.0, 2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.1, 10.0, 10.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 10.1, 1.0, 1.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0, 5.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.0, 3.0, 3.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 1.0, 5.0, 1.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0, 1.0, 10.0, 11.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([100.0, 1.0, 2.0, 100.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 100.0, 10.1, 100.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5.0, -1.0, 0.0, 1.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.3, 3.3, 3.3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 10.0, 4.0, 4.1, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 1.1, 5.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 1.0, 5.0, 100.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5.0, -4.0, 1.0, 2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5.0, -4.0, 0.0, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 100.0, 100.1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.7, 7.7, 1.0],)",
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
            "args": "([5.0, 5.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.0, 7.0, 7.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2.0, 0.0, 2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.1, 0.5, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.0, 1.0, 4.0, 2.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 20.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.7, 7.7, 7.7],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10.0, -5.0, 0.0, 5.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 5.0, 1.0],)",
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
            "args": "([10, -5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, True, 3.5, 'x', False],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 3.14, 'b'],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2.0, 3, 'x', None],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 100, 99.9],)",
            "kwargs": "{}"
          },
          {
            "args": "(['1', 2.5, None, {}],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.5, 3.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 'hello', None, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2.0, 3.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "(['1.0', 'hello', None, {}],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 0],)",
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
            "args": "('hello world!',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('!@#$',)",
            "kwargs": "{}"
          },
          {
            "args": "('AbC',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello world',)",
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
            "args": "(30,)",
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
            "args": "(4,)",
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
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(24,)",
            "kwargs": "{}"
          },
          {
            "args": "(16,)",
            "kwargs": "{}"
          },
          {
            "args": "(21,)",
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
            "args": "(12,)",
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
            "args": "(30,)",
            "kwargs": "{}"
          },
          {
            "args": "(32,)",
            "kwargs": "{}"
          },
          {
            "args": "(91,)",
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
            "args": "([5, 6, 7, 8],)",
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
            "args": "([3, 1, 2, 1, 3, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 2, -1, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 6, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 10, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 2, -1, 3, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 8, 7, 9, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 2, 1, 3, 4, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 1, 2, 1, 3, 3],)",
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
            "args": "('world',)",
            "kwargs": "{}"
          },
          {
            "args": "('PyThOn 3.10',)",
            "kwargs": "{}"
          },
          {
            "args": "('WORLD',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBcDeFg',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('123!@#',)",
            "kwargs": "{}"
          },
          {
            "args": "('Test String',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBc123XyZ',)",
            "kwargs": "{}"
          },
          {
            "args": "('PYTHON',)",
            "kwargs": "{}"
          },
          {
            "args": "('python',)",
            "kwargs": "{}"
          },
          {
            "args": "('Test123',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('PyThOn 3.10!',)",
            "kwargs": "{}"
          },
          {
            "args": "('hello',)",
            "kwargs": "{}"
          },
          {
            "args": "('HeLlO wOrLd',)",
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
            "args": "(['hello'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['a', '', 'b'],)",
            "kwargs": "{}"
          },
          {
            "args": "([''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', '', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['x', 'y', 'z'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['longstring'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['test'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', 'world'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['Test', '123', 'End'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['start', '', 'middle', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', 'test', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', ' world'],)",
            "kwargs": "{}"
          },
          {
            "args": "(['', ''],)",
            "kwargs": "{}"
          },
          {
            "args": "(['xyz'],)",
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
            "args": "(['x', 'y', 'z'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['b', 'c', 'd'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'apricot', 'ape'], 'ap')",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', 'c'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['', 'a', ''], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'app'], 'app')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'apricot', 'banana'], 'ap')",
            "kwargs": "{}"
          },
          {
            "args": "(['a', '', 'abc'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['test', 'testing'], 'test')",
            "kwargs": "{}"
          },
          {
            "args": "(['bca', 'bda', 'bce'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'app'], 'appl')",
            "kwargs": "{}"
          },
          {
            "args": "([], 'test')",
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
            "args": "([1, -1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, 10, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-100],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -3, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, 0, 5, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -5, 5, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -10, -1],)",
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
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, 0, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 0, 5, -5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 0, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 5, -1],)",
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
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(25,)",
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
            "args": "([-4, 0, 1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -2, 1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([-6, 11, -6, 1], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -10],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "([10, 1, 20, 5, 30, 40],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 10, 4, 5, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 1, 200, 2, 300, 3, 400],)",
            "kwargs": "{}"
          },
          {
            "args": "([99],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 11, 12, 20, 13, 14],)",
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
            "args": "([1, 1, 2, 3, 3, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5, -1, 0, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, -1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 10, -5, 0, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.5, 2.0, 1.5, 3.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5, -1, 0, 5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1, -1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 0, 1, -1],)",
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
            "args": "([-10, -5, -1, -100],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -1, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([-100, -50, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -1, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -20, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -20, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 5],)",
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
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(70,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(17,)",
            "kwargs": "{}"
          },
          {
            "args": "(11,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "([10, 20, 30, 40, 50],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 1, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 1, 8, 2, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 7, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 20, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5, -3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, 2, 3],)",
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
        "task_id": "HumanEval/38",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "decode_cyclic",
        "inputs": [
          {
            "args": "('BCAEFD',)",
            "kwargs": "{}"
          },
          {
            "args": "('BCAD',)",
            "kwargs": "{}"
          },
          {
            "args": "('BCADE',)",
            "kwargs": "{}"
          },
          {
            "args": "('231564',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 15,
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
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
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
            "args": "([-1.0, 0.0, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.0, 7.0, 7.0, 7.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.5, 2.5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10.0, 20.0, 30.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0, 10.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.0, 3.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0, 0.0, 0.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1.0, 1.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7.7, 7.7, 7.7],)",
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
            "args": "([0, 0, 0],)",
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
            "args": "([1, -1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5, 10],)",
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
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(1,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(2,)",
            "kwargs": "{}"
          },
          {
            "args": "(4,)",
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
          1,
          1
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
            "args": "([-1, 0, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([999, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, -5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 0, 5],)",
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
            "args": "([0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 5, -5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0, 3],)",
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
            "args": "(255, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(3, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 8)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 0,
        "errors": [
          "timeout",
          "execution error or missing result",
          "timeout"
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
            "args": "(4.5, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(12, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(3.5, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(7.5, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(3.5, 4)",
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
            "args": "(8,)",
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
            "args": "([1, 5, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 3, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0, 2.0, 3.0, 4.0, 5.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -5, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 4, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([20, 10],)",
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
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('abba',)",
            "kwargs": "{}"
          },
          {
            "args": "('abca',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBbA',)",
            "kwargs": "{}"
          },
          {
            "args": "('racecar',)",
            "kwargs": "{}"
          },
          {
            "args": "('Racecar',)",
            "kwargs": "{}"
          },
          {
            "args": "('AbA',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBa',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcba',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcbaX',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abba',)",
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
            "args": "(1, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 13)",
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
            "args": "([10], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], 99)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 7], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, 2], 99)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([5], 99)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4], 7)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 1, 0], -1)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 6, 7], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([100, 200], 5)",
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
        "task_id": "HumanEval/50",
        "seeds": [
          0,
          1,
          2
        ],
        "doctest_source": "local prompt",
        "entry_point": "decode_shift",
        "inputs": [
          {
            "args": "('fgh',)",
            "kwargs": "{}"
          },
          {
            "args": "('e',)",
            "kwargs": "{}"
          },
          {
            "args": "('j',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 11,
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
            "args": "('abcdef\\\\nghijklm',)",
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
            "args": "('AEIOUaeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBcDeFg',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiouAEIOU',)",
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
            "args": "([], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 3], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 10, 15], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([99], 100)",
            "kwargs": "{}"
          },
          {
            "args": "([100], 100)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, -10], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([5], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([9], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([10], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -10, -1], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -10, -1], -1)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 99], 100)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -5, 0], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([0], 1)",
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
            "args": "(-1, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(-1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(-4, -2)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 200)",
            "kwargs": "{}"
          },
          {
            "args": "(-500, 100)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-5, -7)",
            "kwargs": "{}"
          },
          {
            "args": "(-10, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(0, -4)",
            "kwargs": "{}"
          },
          {
            "args": "(10, -4)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(-5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(-4, -6)",
            "kwargs": "{}"
          },
          {
            "args": "(10, -3)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-8, 0)",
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
            "args": "('abc', '')",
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
            "args": "('', 'abc')",
            "kwargs": "{}"
          },
          {
            "args": "('a', '')",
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
            "args": "(2,)",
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
            "args": "(6,)",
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
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('<><>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<<>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<<',)",
            "kwargs": "{}"
          },
          {
            "args": "('>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<><<>>',)",
            "kwargs": "{}"
          },
          {
            "args": "('<><',)",
            "kwargs": "{}"
          },
          {
            "args": "('><',)",
            "kwargs": "{}"
          },
          {
            "args": "('<><><>',)",
            "kwargs": "{}"
          },
          {
            "args": "('>',)",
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
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 2],)",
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
            "args": "([3, 3, 3, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1],)",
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
            "args": "([10, 20, 30], [40, 50, 60])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3, 3], [2, 3, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [4, 5, 6])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], [1, 2, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3], [1, 2, 2, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([], [1, 2, 3])",
            "kwargs": "{}"
          },
          {
            "args": "([], [])",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20], [30, 40])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3, 3], [2, 3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], [3, 4])",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 3], [1, 3, 3, 4])",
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
            "args": "(33,)",
            "kwargs": "{}"
          },
          {
            "args": "(999999,)",
            "kwargs": "{}"
          },
          {
            "args": "(6,)",
            "kwargs": "{}"
          },
          {
            "args": "(15,)",
            "kwargs": "{}"
          },
          {
            "args": "(30,)",
            "kwargs": "{}"
          },
          {
            "args": "(49,)",
            "kwargs": "{}"
          },
          {
            "args": "(121,)",
            "kwargs": "{}"
          },
          {
            "args": "(91,)",
            "kwargs": "{}"
          },
          {
            "args": "(39585,)",
            "kwargs": "{}"
          },
          {
            "args": "(14,)",
            "kwargs": "{}"
          },
          {
            "args": "(32,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
            "kwargs": "{}"
          },
          {
            "args": "(9,)",
            "kwargs": "{}"
          },
          {
            "args": "(77,)",
            "kwargs": "{}"
          },
          {
            "args": "(100,)",
            "kwargs": "{}"
          },
          {
            "args": "(1000,)",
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
            "args": "('() ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()())',)",
            "kwargs": "{}"
          },
          {
            "args": "('()',)",
            "kwargs": "{}"
          },
          {
            "args": "('() (()) ((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "(' () () ',)",
            "kwargs": "{}"
          },
          {
            "args": "('((((()))))',)",
            "kwargs": "{}"
          },
          {
            "args": "('(a(b)c) (d) ((e(f(g))))',)",
            "kwargs": "{}"
          },
          {
            "args": "('() () ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()) ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('()  ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('() (()) (())()',)",
            "kwargs": "{}"
          },
          {
            "args": "('   ',)",
            "kwargs": "{}"
          },
          {
            "args": "('() (()) (()) ()',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()) () ((()))',)",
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
            "args": "('()()',)",
            "kwargs": "{}"
          },
          {
            "args": "('((()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()',)",
            "kwargs": "{}"
          },
          {
            "args": "(')(',)",
            "kwargs": "{}"
          },
          {
            "args": "('(()))',)",
            "kwargs": "{}"
          },
          {
            "args": "('())',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 3,
        "errors": [
          "syntax error",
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
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 0, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([9],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 2],)",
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
            "args": "('rhythm',)",
            "kwargs": "{}"
          },
          {
            "args": "('strength',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('BeautifulY',)",
            "kwargs": "{}"
          },
          {
            "args": "('fly',)",
            "kwargs": "{}"
          },
          {
            "args": "('AEIOU',)",
            "kwargs": "{}"
          },
          {
            "args": "('try',)",
            "kwargs": "{}"
          },
          {
            "args": "('rhythmz',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiouAEIOU',)",
            "kwargs": "{}"
          },
          {
            "args": "('strengthy',)",
            "kwargs": "{}"
          },
          {
            "args": "('beautifuly',)",
            "kwargs": "{}"
          },
          {
            "args": "('y',)",
            "kwargs": "{}"
          },
          {
            "args": "('Programming',)",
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
          },
          {
            "args": "(123, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(456, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(1234, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(987, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(4567, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(123, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 1)",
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
          },
          {
            "args": "('abcdef',)",
            "kwargs": "{}"
          },
          {
            "args": "('ABC',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('AB',)",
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
            "args": "('0 apples and 0 oranges', 5)",
            "kwargs": "{}"
          },
          {
            "args": "('10 apples and 0 oranges', 15)",
            "kwargs": "{}"
          },
          {
            "args": "('0 apples and 10 oranges', 15)",
            "kwargs": "{}"
          },
          {
            "args": "('5 apples and 5 oranges', 10)",
            "kwargs": "{}"
          },
          {
            "args": "('0 apples and 0 oranges', 0)",
            "kwargs": "{}"
          },
          {
            "args": "('1000 apples and 500 oranges', 1500)",
            "kwargs": "{}"
          },
          {
            "args": "('0 apples and 10 oranges', 12)",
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
            "args": "([8, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([6, 2, 6, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 1, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 8, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([8, 2, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 12],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 8, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([6, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 6, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([8, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 2, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 3, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([8, 4, 6, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 2, 1, 6, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 4, 9],)",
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
            "args": "([1, 1, 1, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 10, 10, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 2, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 1, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1, 2, 2],)",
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
            "args": "(['hello', 'world', 'python'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['cat', 'dog', 'bird'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'apply', 'apricot'], 'ap')",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', 'c'], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', '', 'world'], 'l')",
            "kwargs": "{}"
          },
          {
            "args": "(['test', 'other'], 'test')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana', 'cherry'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['start', 'middle', 'end'], 'start')",
            "kwargs": "{}"
          },
          {
            "args": "(['xyz', 'pqr', 'stu'], 'a')",
            "kwargs": "{}"
          },
          {
            "args": "(['hello', 'world'], 'z')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'apply'], 'appl')",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b', ''], '')",
            "kwargs": "{}"
          },
          {
            "args": "(['short', 'longstring'], 'longstring')",
            "kwargs": "{}"
          },
          {
            "args": "(['apple', 'banana', 'apple'], 'apple')",
            "kwargs": "{}"
          },
          {
            "args": "(['Apple', 'apple', 'APPLE'], 'a')",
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
            "args": "([10, 2, 8, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 3, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, 0, 5, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([3, 1, 4, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, 5, -5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-10, -9, -8, -7, -6, 5],)",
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
            "args": "(5, 5, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 12, 13)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 8)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 3, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 4, 6)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(6, 8, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 6, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 4, 5)",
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
            "args": "([1, 2, 3], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 1], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 1], 2)",
            "kwargs": "{}"
          },
          {
            "args": "([], 10)",
            "kwargs": "{}"
          },
          {
            "args": "([0, 0, 0], 0)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 5, -1], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 1], 4)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2], 3)",
            "kwargs": "{}"
          },
          {
            "args": "([5], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([6], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3], 10)",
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
            "args": "([1, 2, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 9, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4, 5],)",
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
          },
          {
            "args": "([], ['a'])",
            "kwargs": "{}"
          },
          {
            "args": "(['a', 'b'], ['cc'])",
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
            "args": "(42,)",
            "kwargs": "{}"
          },
          {
            "args": "(18,)",
            "kwargs": "{}"
          },
          {
            "args": "(60,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(78,)",
            "kwargs": "{}"
          },
          {
            "args": "(12,)",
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
            "args": "(210,)",
            "kwargs": "{}"
          },
          {
            "args": "(66,)",
            "kwargs": "{}"
          },
          {
            "args": "(99,)",
            "kwargs": "{}"
          },
          {
            "args": "(10,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 2,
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
            "args": "(64, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 1)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(9, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(27, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 10)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 100)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 100)",
            "kwargs": "{}"
          },
          {
            "args": "(4, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(0, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(-8, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(64, 2)",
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
            "args": "(-8,)",
            "kwargs": "{}"
          },
          {
            "args": "(27,)",
            "kwargs": "{}"
          },
          {
            "args": "(-27,)",
            "kwargs": "{}"
          },
          {
            "args": "(26,)",
            "kwargs": "{}"
          },
          {
            "args": "(125,)",
            "kwargs": "{}"
          },
          {
            "args": "(-125,)",
            "kwargs": "{}"
          },
          {
            "args": "(124,)",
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
          },
          {
            "args": "('104689C',)",
            "kwargs": "{}"
          },
          {
            "args": "('104689CDEF',)",
            "kwargs": "{}"
          },
          {
            "args": "('2357BD',)",
            "kwargs": "{}"
          },
          {
            "args": "('2357B',)",
            "kwargs": "{}"
          },
          {
            "args": "('104689',)",
            "kwargs": "{}"
          },
          {
            "args": "('10468',)",
            "kwargs": "{}"
          },
          {
            "args": "('2357',)",
            "kwargs": "{}"
          },
          {
            "args": "('1014689',)",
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
          },
          {
            "args": "(14,)",
            "kwargs": "{}"
          },
          {
            "args": "(16,)",
            "kwargs": "{}"
          },
          {
            "args": "(31,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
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
            "args": "([-1, 5, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, 2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 0, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, -2, 3, -3],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -10],)",
            "kwargs": "{}"
          },
          {
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 0, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, -2, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 0, 4],)",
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
            "args": "('aa',)",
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
            "args": "('adb',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyy',)",
            "kwargs": "{}"
          },
          {
            "args": "('aba',)",
            "kwargs": "{}"
          },
          {
            "args": "('abdc',)",
            "kwargs": "{}"
          },
          {
            "args": "('aabc',)",
            "kwargs": "{}"
          },
          {
            "args": "('abc',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdef',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcdeaf',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcde',)",
            "kwargs": "{}"
          },
          {
            "args": "('abccde',)",
            "kwargs": "{}"
          },
          {
            "args": "('abca',)",
            "kwargs": "{}"
          },
          {
            "args": "('aabbc',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyz',)",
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
            "args": "([3.7, 3.3, 3.0, 2.7, 2.3, 2.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.7, 0.0, 0.5, 0.0],)",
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
            "args": "([3.71],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.31],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.01],)",
            "kwargs": "{}"
          },
          {
            "args": "([2.71],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.31],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0001],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([3.7, 3.3, 3.0, 2.7, 2.3, 2.0, 1.7, 1.3, 1.0, 0.7, 0.0],)",
            "kwargs": "{}"
          },
          {
            "args": "([2.01],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.71],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.01],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.71],)",
            "kwargs": "{}"
          },
          {
            "args": "([0.01],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([1.0],)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('ab',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcd',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('aa',)",
            "kwargs": "{}"
          },
          {
            "args": "('xy',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 4,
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
          },
          {
            "args": "(0,)",
            "kwargs": "{}"
          },
          {
            "args": "(5,)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
            "args": "(5,)",
            "kwargs": "{}"
          },
          {
            "args": "(10000,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
            "kwargs": "{}"
          },
          {
            "args": "(9999,)",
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
            "args": "(15,)",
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
          2,
          1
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
            "args": "([1, 2, 3, 4, 5, 6],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 20, 3, 30, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 8, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, -2, 5, 8, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5, 8],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 1, 20, 3, 40],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 20, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 2, 20, 4, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([8],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 3, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([2, 4, 6],)",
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
            "args": "('Hello World!!!',)",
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
            "args": "('a1B',)",
            "kwargs": "{}"
          },
          {
            "args": "('  ',)",
            "kwargs": "{}"
          },
          {
            "args": "(' !@# ',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBc',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b  c',)",
            "kwargs": "{}"
          },
          {
            "args": "('a b c',)",
            "kwargs": "{}"
          },
          {
            "args": "('b a',)",
            "kwargs": "{}"
          },
          {
            "args": "('1a b2',)",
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
            "args": "([[5, 1, 5], [1, 5, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 99)",
            "kwargs": "{}"
          },
          {
            "args": "([[], []], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [2, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2], [3, 4]], 5)",
            "kwargs": "{}"
          },
          {
            "args": "([[], [1, 2]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 5], [5, 1]], 1)",
            "kwargs": "{}"
          },
          {
            "args": "([[1, 2, 1], [1, 1, 1]], 1)",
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
            "args": "([4, 1, 3, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20, 30],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 5, 3, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([9, 1, 5, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 8, 6, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([10, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([42],)",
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
            "args": "('et',)",
            "kwargs": "{}"
          },
          {
            "args": "('z',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('a',)",
            "kwargs": "{}"
          },
          {
            "args": "('A',)",
            "kwargs": "{}"
          },
          {
            "args": "('g',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyz',)",
            "kwargs": "{}"
          },
          {
            "args": "('123!@#',)",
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
            "args": "([1, 2, 3, 4, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 4, 3, 2, 1],)",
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
            "args": "([5],)",
            "kwargs": "{}"
          },
          {
            "args": "([-1, -2, -3, -1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 3, 4],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 3, 2, 1],)",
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
            "args": "([10, 20, 10, 30, 20],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 5, 5],)",
            "kwargs": "{}"
          },
          {
            "args": "([1],)",
            "kwargs": "{}"
          },
          {
            "args": "([10],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2, 3],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -3, -2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -10, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 2, 2],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -3, -2, 0],)",
            "kwargs": "{}"
          },
          {
            "args": "([7, 7, 7, 7],)",
            "kwargs": "{}"
          },
          {
            "args": "([5, 1, 5, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([-5, -1, -3, 0],)",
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
            "args": "('I am happy! What about you? I am tired.',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('! ? . ',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am bored.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am bored! This is fine.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I feel nothing? This is strange.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am tired. I need a break.',)",
            "kwargs": "{}"
          },
          {
            "args": "('Sentence one. Sentence two? Sentence three!',)",
            "kwargs": "{}"
          },
          {
            "args": "('...?!',)",
            "kwargs": "{}"
          },
          {
            "args": "('I stop. Next.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am bored! What is this? I feel bored.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am tired? No, I am not.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I think this is great! Another sentence.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am bored!',)",
            "kwargs": "{}"
          },
          {
            "args": "('First sentence. I am bored.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I start. Another sentence.',)",
            "kwargs": "{}"
          },
          {
            "args": "('Sentence one. Sentence two?',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am tired! What is up? I think so.',)",
            "kwargs": "{}"
          },
          {
            "args": "('! I start here. Another sentence.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I think this. What is happening? i am fine!',)",
            "kwargs": "{}"
          },
          {
            "args": "('I think so?',)",
            "kwargs": "{}"
          },
          {
            "args": "('First sentence. Second sentence.',)",
            "kwargs": "{}"
          },
          {
            "args": "('I am happy! I am sad?',)",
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
            "args": "(0, 5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, 5, 5)",
            "kwargs": "{}"
          },
          {
            "args": "(5, -5, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(10, 3, 7)",
            "kwargs": "{}"
          },
          {
            "args": "(2, 2, 2)",
            "kwargs": "{}"
          },
          {
            "args": "(-5, 3, -2)",
            "kwargs": "{}"
          },
          {
            "args": "(1, 2, 4)",
            "kwargs": "{}"
          },
          {
            "args": "(1, -1, 0)",
            "kwargs": "{}"
          },
          {
            "args": "(-5, -2, -3)",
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
            "args": "('Apple',)",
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
            "args": "('aeiouaeiou',)",
            "kwargs": "{}"
          }
        ],
        "skipped_calls": 1,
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
          },
          {
            "args": "([4, 6, 9, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 6, 2, 9],)",
            "kwargs": "{}"
          },
          {
            "args": "([1, 4, 6, 8, 9],)",
            "kwargs": "{}"
          },
          {
            "args": "([4, 2, 1],)",
            "kwargs": "{}"
          },
          {
            "args": "([999983],)",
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
            "args": "({'key1': 'value1'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'KEY1': 'value1'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'x': 'y'},)",
            "kwargs": "{}"
          },
          {
            "args": "({'x': 1},)",
            "kwargs": "{}"
          },
          {
            "args": "({'X': 1},)",
            "kwargs": "{}"
          },
          {
            "args": "({'a': 1, 'B': 2},)",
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
          },
          {
            "args": "(4,)",
            "kwargs": "{}"
          },
          {
            "args": "(7,)",
            "kwargs": "{}"
          },
          {
            "args": "(3,)",
            "kwargs": "{}"
          },
          {
            "args": "(8,)",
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
            "args": "(-37, -42)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 5000)",
            "kwargs": "{}"
          },
          {
            "args": "(7, 3)",
            "kwargs": "{}"
          },
          {
            "args": "(999, 999)",
            "kwargs": "{}"
          },
          {
            "args": "(-33, -77)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 500)",
            "kwargs": "{}"
          },
          {
            "args": "(12345, 670)",
            "kwargs": "{}"
          },
          {
            "args": "(100, 50)",
            "kwargs": "{}"
          },
          {
            "args": "(-33, -44)",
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
            "args": "('AEIOU',)",
            "kwargs": "{}"
          },
          {
            "args": "('',)",
            "kwargs": "{}"
          },
          {
            "args": "('xyz123',)",
            "kwargs": "{}"
          },
          {
            "args": "('AEi',)",
            "kwargs": "{}"
          },
          {
            "args": "('aBEc',)",
            "kwargs": "{}"
          },
          {
            "args": "('aeiou',)",
            "kwargs": "{}"
          },
          {
            "args": "('AbCdEf',)",
            "kwargs": "{}"
          },
          {
            "args": "('Abcde',)",
            "kwargs": "{}"
          },
          {
            "args": "('AbCdEfG',)",
            "kwargs": "{}"
          },
          {
            "args": "('aEiOu',)",
            "kwargs": "{}"
          },
          {
            "args": "('abcDEF',)",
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
            "args": "('14.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-14.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-14.3',)",
            "kwargs": "{}"
          },
          {
            "args": "('-15.3',)",
            "kwargs": "{}"
          },
          {
            "args": "('0.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-0.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('-15.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('14.4',)",
            "kwargs": "{}"
          },
          {
            "args": "('14.6',)",
            "kwargs": "{}"
          },
          {
            "args": "('0.4',)",
            "kwargs": "{}"
          },
          {
            "args": "('-0.4',)",
            "kwargs": "{}"
          },
          {
            "args": "('-1.5',)",
            "kwargs": "{}"
          },
          {
            "args": "('0',)",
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
