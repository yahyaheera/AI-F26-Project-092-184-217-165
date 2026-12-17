"""Topic-specific self-test questions for Active Recall (< 60% mastery).
Unknown topics fall back to generic prompts.
"""

BANK = {
    "Minimax & Alpha-Beta Pruning": [
        ("What do alpha and beta represent, and when do you prune?",
         "Alpha = best value MAX can already guarantee, beta = best value MIN can guarantee. Prune when alpha >= beta."),
        ("What is the best-case complexity of alpha-beta with perfect move ordering?",
         "O(b^(m/2)), versus O(b^m) for plain minimax, so it searches about twice as deep."),
    ],
    "ID3 Decision Trees & Entropy": [
        ("Write the formulas for entropy and information gain.",
         "H(S) = -sum(p_i * log2 p_i). Gain(S,A) = H(S) - sum(|S_v|/|S| * H(S_v))."),
        ("When does ID3 stop splitting, and what is its known bias?",
         "Stops when all examples share a class, no attributes remain, or a subset is empty. It favours attributes with many values."),
    ],
    "Forward Chaining Expert Systems": [
        ("How does forward chaining differ from backward chaining?",
         "Forward is data-driven: fire rules whose premises hold until a fixpoint or the goal. Backward is goal-driven: start from the goal and look for supporting rules."),
    ],
    "Disk Scheduling & TRIM": [
        ("Compare FCFS, SSTF, SCAN and C-SCAN.",
         "FCFS is fair but slow. SSTF is fast but can starve far requests. SCAN sweeps like an elevator. C-SCAN sweeps one way and jumps back for more uniform waits."),
        ("What does TRIM do on an SSD?",
         "It tells the SSD which blocks the OS no longer uses so garbage collection can erase them, reducing write amplification."),
    ],
    "POSIX Pipes & Fork IPC": [
        ("What do fd[0] and fd[1] mean after pipe(fd), and what must you do after fork()?",
         "fd[0] is the read end, fd[1] the write end. Each process closes the end it does not use."),
        ("When does read() on a pipe return 0?",
         "Only when every write end is closed (EOF). Forgetting to close an unused write end makes the reader hang."),
    ],
    "Round Robin CPU Scheduling": [
        ("How does the time quantum affect Round Robin?",
         "Very large quantum behaves like FCFS. Very small quantum causes heavy context-switch overhead. Average waiting time is not guaranteed to be minimal."),
    ],
    "IPv4 Subnetting & CIDR": [
        ("For a /26, give the mask, block size and usable hosts.",
         "Mask 255.255.255.192, 64 addresses per block, 62 usable hosts (2^(32-26) - 2)."),
        ("How do you find the network address of a host?",
         "Bitwise AND the IP address with the subnet mask."),
    ],
    "TCP Congestion Control": [
        ("Describe slow start and congestion avoidance.",
         "Slow start doubles cwnd each RTT until ssthresh. Congestion avoidance then adds 1 MSS per RTT."),
        ("What happens on a timeout versus three duplicate ACKs?",
         "Timeout: ssthresh = cwnd/2 and cwnd = 1 MSS. Triple dup ACK: fast retransmit/recovery, cwnd is halved."),
    ],
    "Partial Derivatives & Gradients": [
        ("What does the gradient tell you geometrically?",
         "It points in the direction of steepest increase, its length is the maximum rate of change, and it is perpendicular to level curves."),
        ("How do you compute a directional derivative?",
         "D_u f = grad(f) . u, where u is a unit vector."),
    ],
    "Double & Triple Integrals": [
        ("What is the geometric meaning of a double integral over region R?",
         "It computes the signed volume under the surface z = f(x, y) over the 2D region R."),
        ("When should you switch to polar coordinates for a double integral?",
         "When the region R is circular/annular or the integrand contains x^2 + y^2; remember dA = r dr dtheta."),
    ],
    "Moore to Mealy Machine Conversion": [
        ("What is the key difference between a Moore machine and a Mealy machine?",
         "In a Moore machine, output depends only on the current state. In a Mealy machine, output depends on both the current state and the current input."),
        ("How do you convert a Moore machine to an equivalent Mealy machine?",
         "Keep the same states and transitions, and move each destination state's output onto the incoming transition edge."),
    ],
    "DFA, NFA & Regular Expressions": [
        ("Can an NFA accept a language that no DFA can accept?",
         "No. By subset construction, every NFA has an equivalent DFA accepting the exact same regular language."),
        ("What are the two main differences between DFA and NFA?",
         "An NFA allows epsilon transitions and zero, one, or multiple next states per (state, symbol) pair; a DFA has exactly one transition per pair."),
    ],
    "ADO.NET SQL Server & MDI Forms": [
        ("Why should you always use parameterized queries in ADO.NET?",
         "They prevent SQL injection attacks and handle data type formatting safely."),
        ("How do you configure an MDI parent-child relationship in WinForms?",
         "Set IsMdiContainer = true on the parent form, then assign child.MdiParent = this before calling child.Show()."),
    ],
    "Argumentative Essay & Synthesis Structure": [
        ("What makes a thesis statement strong in an argumentative essay?",
         "It takes a clear, debatable stance and previews the main supporting claims without simply announcing the topic."),
        ("What is the purpose of a counter-argument and rebuttal?",
         "It acknowledges an opposing viewpoint fairly and refutes it with evidence, strengthening your credibility."),
    ],
    "Constitutional History & Governance": [
        ("What was the significance of the Objectives Resolution of 1949?",
         "It established the foundational principles for Pakistan's future constitutions, affirming sovereignty of Allah, democracy, and minority rights."),
        ("Compare the 1956, 1962, and 1973 Constitutions in terms of government system.",
         "1956 was parliamentary, 1962 was presidential, and 1973 restored a federal parliamentary system with a bicameral legislature."),
    ],
    "Segmentation, Targeting & Positioning (STP)": [
        ("List the four common bases of market segmentation.",
         "Geographic, demographic, psychographic, and behavioral segmentation."),
        ("How does positioning differ from targeting?",
         "Targeting selects which segments to serve; positioning shapes how the brand is perceived relative to competitors in the target customer's mind."),
    ],
}

GENERIC = [
    ("Define the core mechanism and when it is applied.", "Answer from your lecture notes."),
    ("What are the trade-offs or failure modes?", "Think time/space cost, assumptions, edge cases."),
    ("Solve one past-paper problem from scratch in 15 minutes, no notes.", "Check against the marking scheme."),
]


def cards_for(topic: str):
    return BANK.get(topic, GENERIC)
