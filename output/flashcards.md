# Targeted Active-Recall Flashcards (Mastery < 60%)

Answer each question from memory first, then expand the answer to check.

## 1. Minimax & Alpha-Beta Pruning (CS-301 Artificial Intelligence)
Quiz mastery: 45% | Exam: 2026-12-22

**Q1.** What do alpha and beta represent, and when do you prune?

<details><summary>Answer</summary>Alpha = best value MAX can already guarantee, beta = best value MIN can guarantee. Prune when alpha >= beta.</details>

**Q2.** What is the best-case complexity of alpha-beta with perfect move ordering?

<details><summary>Answer</summary>O(b^(m/2)), versus O(b^m) for plain minimax, so it searches about twice as deep.</details>

## 2. Disk Scheduling & TRIM (CS-210 Operating Systems)
Quiz mastery: 40% | Exam: 2026-12-24

**Q1.** Compare FCFS, SSTF, SCAN and C-SCAN.

<details><summary>Answer</summary>FCFS is fair but slow. SSTF is fast but can starve far requests. SCAN sweeps like an elevator. C-SCAN sweeps one way and jumps back for more uniform waits.</details>

**Q2.** What does TRIM do on an SSD?

<details><summary>Answer</summary>It tells the SSD which blocks the OS no longer uses so garbage collection can erase them, reducing write amplification.</details>

## 3. POSIX Pipes & Fork IPC (CS-210 Operating Systems)
Quiz mastery: 52% | Exam: 2026-12-24

**Q1.** What do fd[0] and fd[1] mean after pipe(fd), and what must you do after fork()?

<details><summary>Answer</summary>fd[0] is the read end, fd[1] the write end. Each process closes the end it does not use.</details>

**Q2.** When does read() on a pipe return 0?

<details><summary>Answer</summary>Only when every write end is closed (EOF). Forgetting to close an unused write end makes the reader hang.</details>

## 4. IPv4 Subnetting & CIDR (CS-312 Computer Networks)
Quiz mastery: 48% | Exam: 2026-12-26

**Q1.** For a /26, give the mask, block size and usable hosts.

<details><summary>Answer</summary>Mask 255.255.255.192, 64 addresses per block, 62 usable hosts (2^(32-26) - 2).</details>

**Q2.** How do you find the network address of a host?

<details><summary>Answer</summary>Bitwise AND the IP address with the subnet mask.</details>

## 5. ID3 Decision Trees & Entropy (CS-301 Artificial Intelligence)
Quiz mastery: 55% | Exam: 2026-12-22

**Q1.** Write the formulas for entropy and information gain.

<details><summary>Answer</summary>H(S) = -sum(p_i * log2 p_i). Gain(S,A) = H(S) - sum(|S_v|/|S| * H(S_v)).</details>

**Q2.** When does ID3 stop splitting, and what is its known bias?

<details><summary>Answer</summary>Stops when all examples share a class, no attributes remain, or a subset is empty. It favours attributes with many values.</details>

## 6. Moore to Mealy Machine Conversion (CS-320 Automata Theory)
Quiz mastery: 54% | Exam: 2026-12-29

**Q1.** What is the key difference between a Moore machine and a Mealy machine?

<details><summary>Answer</summary>In a Moore machine, output depends only on the current state. In a Mealy machine, output depends on both the current state and the current input.</details>

**Q2.** How do you convert a Moore machine to an equivalent Mealy machine?

<details><summary>Answer</summary>Keep the same states and transitions, and move each destination state's output onto the incoming transition edge.</details>

## 7. Double & Triple Integrals (MATH-205 Multivariable Calculus)
Quiz mastery: 58% | Exam: 2026-12-28

**Q1.** What is the geometric meaning of a double integral over region R?

<details><summary>Answer</summary>It computes the signed volume under the surface z = f(x, y) over the 2D region R.</details>

**Q2.** When should you switch to polar coordinates for a double integral?

<details><summary>Answer</summary>When the region R is circular/annular or the integrand contains x^2 + y^2; remember dA = r dr dtheta.</details>

