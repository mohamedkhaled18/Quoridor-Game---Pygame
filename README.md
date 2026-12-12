# Quoridor Game

A Python-based implementation of the classic **Quoridor board game**, developed using Pygame. The project supports both Human vs Human and Human vs AI gameplay.

## Project Overview

Quoridor is a strategy board game played on a 9×9 grid. Each player attempts to reach the opposite side of the board while using walls to block or delay the opponent.

Players can either move their pawn or place a wall during their turn. A wall cannot completely block the opponent from reaching their goal.

## Features

- Human vs Human gameplay.
- Human vs AI gameplay.
- AI opponent using Minimax with Alpha-Beta Pruning.
- Legal movement validation.
- Straight and diagonal jump mechanics.
- Wall placement validation, including overlap and crossing restrictions.
- BFS-based shortest-path checking to ensure both players retain a path to their goal.
- Interactive Pygame interface.
- Player information panels and turn indicators.
- Winner detection and game restart.
- AI difficulty controlled through search depth.

## Technologies Used

- **Python** — Main programming language.
- **Pygame** — Graphical user interface and game rendering.
- **Minimax** — AI decision-making algorithm.
- **Alpha-Beta Pruning** — Reduces the search space.
- **Breadth-First Search (BFS)** — Calculates shortest paths and validates wall placement.

## Project Structure

```text
Quoridor/
│
├── AI/
│   ├── AIAgent.py
│   ├── minimax.py
│   └── alpha_beta.py
│   
│
├── Game/
│   ├── Board.py
│   ├── GameState.py
│   ├── Player.py
│   └── pathfinding.py
│
├── UI/
│   ├── Renderer.py
│   └── StartScreen.py
│
├── constants.py
├── utils_functions.py
└── main.py
```

## Installation and Execution

### Requirements

- Python 3
- Pygame

### Install Dependencies

```bash
pip install pygame
```

### Run the Game

From the project directory, execute:

```bash
python main.py
```

## How to Play

1. Launch the game.
2. Select the desired game mode.
3. Enter player names and configure the available settings.
4. Move your pawn toward the opposite side of the board.
5. Place walls strategically to slow down your opponent.
6. The first player to reach the opposite side wins.

### Controls

| Input | Action |
|---|---|
| Mouse Click | Select a move or place a wall |
| H | Select horizontal wall orientation |
| V | Select vertical wall orientation |

## AI Implementation

The AI uses the Minimax algorithm with Alpha-Beta Pruning to select actions.

The AI evaluates possible moves and wall placements by considering:
- The shortest path distance to each player's goal.
- The remaining number of walls for both players.
- Terminal game states, including winning and losing positions.

The search depth controls how many future moves the AI considers.

## Development Status

The core game mechanics, graphical interface, and AI integration have been implemented. Final testing, code review fixes, and performance evaluation are still in progress.

## Team Members

| Name | ID | Contribution |
|---|---|---|
| [Member 1] | [ID] | [Contribution] |




راجعت الكود كله، وهو **أساس كويس بس لسه فيه ثغرات** لازم تتصلح قبل التسليم.

## الحالة مقارنةً بالمطلوب

| المطلوب | الحالة | ملاحظة |
|---|---|---|
| Minimax | ✅ موجود | AI/minimax.py |
| Alpha-Beta | ⚠️ موجود لكنه **مش بيقلّل أي حاجة** | شوفي المشكلة 1 تحت |
| Heuristic بـ BFS | ✅ | evaluate() بتحسب أقصر طريق للاعبين بـ BFS وبتطرح المسافتين |
| Tempo advantage | ❌ ناقص | الـ PDF طالب "who has the tempo advantage" |
| No-Trapping Rule | ✅ | place_wall بتحط الحيطة وتعمل BFS للاعبين وتشيلها لو قفلت الطريق |
| قواعد الـ pawn والقفز | ✅ | get_legal_moves فيها القفز العادي والقفز الجانبي |
| UI | ✅ | Pygame فيه menu وlegal moves وwall preview وwinner screen |
| Move ordering | ❌ | مش مطلوب صراحةً في Quoridor، بس مهم للتجارب |

## المشاكل اللي لقيتها

**1. الـ Alpha-Beta في AIAgent مش بيشتغل فعلياً.**
في get_best_action بتتبعت alpha وbeta بالقيم الافتراضية (±inf) لكل حركة، وما بتتحدّثش على مستوى الـ root. جرّبت الكود وقست عدد الـ nodes عند depth 2 (العمق اللي بتستخدموه في main.py):

| | عدد الـ clones | الوقت |
|---|---|---|
| Minimax | 16,808 | 6.58 ث |
| Alpha-Beta | 16,808 | 6.52 ث |

الرقمين **متطابقين**، يعني مفيش pruning خالص. وفي المناقشة لو قارنتوا الاتنين هيطلعوا زي بعض. الحل في AIAgent.get_best_action:
alpha = float("-inf")
for action in actions:
    ...
    score = alpha_beta(cloned_state, self.depth - 1, is_AI_player1, False, alpha, float("inf"))
    if score > best_score:
        best_score, best_action = score, action
    alpha = max(alpha, best_score)


**2. بطء شديد وواجهة بتهنّج.** حوالي 6.5 ثانية لحركة الـ AI الأولى عند depth 2، والـ AI شغال في نفس thread الـ Pygame، فالنافذة بتتجمد. السبب الأساسي إن كل حركة بتعمل deepcopy للـ state كله. العمق 3 مش هينفع بالشكل ده. الحلول:
- حطي **move ordering**: جرّبي حركات الـ pawn اللي بتقصّر الطريق الأول، وبعدين الحيطان القريبة من الخصم.
- قلّلي الـ branching: مثلاً الحيطان اللي جنب الـ pawns بس.
- بدل deepcopy اعملي clone خفيف (set copies) أو undo للحركة.

**3. فحص غلط في get_legal_actions.**
السطر ده بيدّي shortest_path الـ position بتاع **الحيطة** كنقطة بداية، مش مكان اللاعب، وكمان الحيطة لسه ما اتحطتش على الـ board وقتها. فالفحص ملوش معنى. الحماية الحقيقية بتحصل في place_wall، فمش بيطلّع نتائج غلط، بس بيضيّع وقت. احذفيه واستني apply_action. وكمان ما بتشيّكيش إن اللاعب **معاه حيطان**، فلو الـ AI خلّص حيطانه بيجرّب 128 حيطة بـ deepcopy بلا فايدة.

**4. الـ Heuristic محتاجة تقوية.** evaluate فيها distance_score + 0.05 * wall_score بس. أضيفي حاجة تمثّل **من عليه الدور** (tempo)، ومعاملات للتجارب (مثلاً وزن الحيطان).

**5. تفاصيل صغيرة:**
- الـ depth = 2 ثابت في main.py، ممكن تعملي مستويات صعوبة (سهل/متوسط/صعب بأعماق مختلفة).
- فيه ملفات __pycache__ قديمة (alpha_beta_pruning, AdversiralSearch) وملفات .pyc في الـ root. احذفيها وضيفي .gitignore.
- مفيش README.md ولا requirements.txt، وكمان مفيش أي كود للتجارب.

## اللي ناقص للتسليم (غير الكود)
1. **سكريبت تجارب**: Minimax مقابل Alpha-Beta (عدد nodes ووقت)، وأعماق 1/2/3، وheuristics مختلفة، وAI ضد random وضد greedy (بيمشي أقصر طريق بس)، مع عدد مرات الفوز.