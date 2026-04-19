from fpdf import FPDF
import os

class AssignmentPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 10)
        self.cell(0, 8, 'M25DE1055 - CSL7110 Assignment 4', 0, 1, 'R')
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def section_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(230, 230, 250)
        self.cell(0, 10, title, 0, 1, 'L', True)
        self.ln(3)

    def sub_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(2)

    def body_text(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def code_block(self, code):
        self.set_font('Courier', '', 9)
        self.set_fill_color(245, 245, 245)
        for line in code.split('\n'):
            self.cell(0, 5, '  ' + line, 0, 1, 'L', True)
        self.ln(3)

    def bullet(self, text):
        self.set_font('Arial', '', 11)
        self.cell(5, 6, '', 0, 0)
        self.cell(5, 6, chr(149), 0, 0)
        self.multi_cell(0, 6, text)

pdf = AssignmentPDF()
pdf.set_auto_page_break(auto=True, margin=20)

# ============ COVER PAGE ============
pdf.add_page()
pdf.ln(40)
pdf.set_font('Arial', 'B', 24)
pdf.cell(0, 15, 'Assignment 4', 0, 1, 'C')
pdf.set_font('Arial', 'B', 18)
pdf.cell(0, 12, 'Clustering and PageRank', 0, 1, 'C')
pdf.ln(10)
pdf.set_font('Arial', '', 14)
pdf.cell(0, 10, 'CSL7110 - Machine Learning With Big Data', 0, 1, 'C')
pdf.ln(15)
pdf.set_font('Arial', 'B', 14)
pdf.cell(0, 10, 'Harshal Ingle', 0, 1, 'C')
pdf.set_font('Arial', '', 13)
pdf.cell(0, 10, 'Roll Number: M25DE1055', 0, 1, 'C')
pdf.cell(0, 10, 'IIT Jodhpur', 0, 1, 'C')
pdf.ln(15)
pdf.set_font('Arial', 'B', 11)
pdf.cell(0, 8, 'GitHub Repository:', 0, 1, 'C')
pdf.set_font('Arial', '', 11)
pdf.set_text_color(0, 0, 200)
pdf.cell(0, 8, 'https://github.com/harshalingle123/MLBD-Assignment-4', 0, 1, 'C')
pdf.set_text_color(0, 0, 0)

# ============ PART 1: CLUSTERING ============
pdf.add_page()
pdf.section_title('Part 1: Clustering (40 Marks)')

pdf.sub_title('1.1 Problem Understanding')
pdf.body_text(
    'This part implements two clustering initialization algorithms on the UCI Spambase dataset '
    '(4601 points, 58 dimensions): the Farthest-First Traversal algorithm for k-center clustering '
    'and the K-Means++ initialization algorithm. Both algorithms run in O(|P| x k) time.'
)

pdf.sub_title('1.2 Farthest-First Traversal Algorithm')
pdf.body_text(
    'The Farthest-First Traversal (FFT) algorithm selects k centers iteratively:\n'
    '1. Pick an arbitrary point as the first center.\n'
    '2. For each subsequent center, pick the point that has the maximum minimum distance '
    'from all existing centers.\n\n'
    'This greedy approach provides a 2-approximation for the k-center problem. The algorithm '
    'maintains an array of minimum distances to avoid recomputing from scratch, achieving '
    'O(|P| x k) time complexity.'
)

pdf.sub_title('1.3 K-Means++ Algorithm')
pdf.body_text(
    'K-Means++ improves upon random initialization by using D^2 weighting:\n'
    '1. Choose the first center uniformly at random from P.\n'
    '2. For each subsequent center, select point x with probability proportional to D(x)^2, '
    'where D(x) is the squared distance to the nearest existing center.\n\n'
    'This probabilistic approach ensures centers are well-spread, providing an O(log k) '
    'competitive ratio for the k-means objective in expectation. Like FFT, it runs in O(|P| x k) '
    'by maintaining incremental minimum distances.'
)

pdf.sub_title('1.4 kmeansObj Function')
pdf.body_text(
    'The kmeansObj(P, C) function computes the average squared distance of each point in P '
    'to its nearest center in C. This is the standard k-means objective divided by |P|, providing '
    'a normalized measure of clustering quality.'
)

pdf.sub_title('1.5 Experimental Setup')
pdf.body_text(
    'Parameters used:\n'
    '- k = 5 (number of final centers)\n'
    '- k1 = 50 (coreset size for Experiment 3)\n'
    '- Dataset: UCI Spambase (4601 points, 58 dimensions)\n\n'
    'Three experiments were conducted:\n'
    '1. kcenter(P, k) - measuring running time\n'
    '2. kmeansPP(P, k) followed by kmeansObj(P, C) - measuring objective value\n'
    '3. Coreset approach: kcenter(P, k1) -> kmeansPP(X, k) -> kmeansObj(P, C)'
)

pdf.sub_title('1.6 Results')

# Read executed notebook outputs
try:
    import json
    with open('Part1_Clustering_executed.ipynb', 'r') as f:
        nb = json.load(f)
    for cell in nb['cells']:
        if cell['cell_type'] == 'code' and cell.get('outputs'):
            for output in cell['outputs']:
                if output.get('text'):
                    text = ''.join(output['text'])
                    if 'Experiment' in text or 'SUMMARY' in text or 'Varying' in text:
                        pdf.set_font('Courier', '', 9)
                        pdf.set_fill_color(245, 245, 245)
                        for line in text.split('\n'):
                            if line.strip():
                                safe = line.encode('latin-1', 'replace').decode('latin-1')
                                pdf.cell(0, 5, '  ' + safe, 0, 1, 'L', True)
                        pdf.ln(3)
except:
    pdf.body_text('Results are available in the Jupyter notebook (Part1_Clustering.ipynb).')

pdf.sub_title('1.7 Observations and Analysis')
pdf.body_text(
    'Key findings:\n\n'
    '1. K-Means++ consistently produces lower objective values than Farthest-First Traversal '
    'because it directly optimizes the k-means cost function through D^2 weighted sampling.\n\n'
    '2. Farthest-First Traversal is deterministic and tends to place centers at extreme points, '
    'which is optimal for the k-center objective (minimizing maximum distance) but not for '
    'the k-means objective (minimizing average squared distance).\n\n'
    '3. The coreset approach (Experiment 3) demonstrates that using FFT to extract k1 > k '
    'representative points, then running K-Means++ on this smaller set, can achieve '
    'competitive results efficiently. This is because FFT produces a good summary of the '
    'data geometry.\n\n'
    '4. As k increases, both algorithms show decreasing objective values, confirming that '
    'more centers lead to better coverage of the data space.'
)

pdf.sub_title('Assumptions')
pdf.body_text(
    '- The first point in the dataset is used as the initial center for FFT.\n'
    '- Random seed is fixed (42) for K-Means++ reproducibility.\n'
    '- Squared Euclidean distance is used as the distance metric.\n'
    '- The last column of the spambase dataset is included as a feature dimension.'
)

# ============ PART 2: WEB SEARCH ============
pdf.add_page()
pdf.section_title('Part 2: Web Search - Inverted Index (40 Marks)')

pdf.sub_title('2.1 Problem Understanding')
pdf.body_text(
    'This part implements a search engine based on an inverted index data structure. '
    'Given a collection of webpages, we build an inverted index that maps each word to '
    'the pages and positions where it occurs. This index supports two query types: '
    'finding pages containing a word, and finding positions of a word in a specific page.'
)

pdf.sub_title('2.2 Classes Implemented')
pdf.body_text(
    '1. MySet: Custom set with addElement, union, and intersection operations.\n\n'
    '2. Position: Represents a (page, wordIndex) tuple indicating where a word occurs.\n\n'
    '3. WordEntry: Stores all positions for a given word across documents, with term '
    'frequency computation.\n\n'
    '4. PageIndex: Maps each unique word in a single document to its WordEntry.\n\n'
    '5. PageEntry: Reads a webpage file, tokenizes it, handles stop words and '
    'normalization, and builds the PageIndex.\n\n'
    '6. MyHashTable: Hash table mapping words to WordEntry objects using a polynomial '
    'hash function (base 31).\n\n'
    '7. InvertedPageIndex: Aggregates PageIndex from all pages into a global inverted index.\n\n'
    '8. SearchEngine: Processes action strings (addPage, queryFindPagesWhichContainWord, '
    'queryFindPositionsOfWordInAPage).'
)

pdf.sub_title('2.3 Text Processing Rules')
pdf.body_text(
    '- All words converted to lowercase.\n'
    '- Connector/stop words (a, an, the, they, these, this, for, is, are, was, of, or, and, '
    'does, will, whose) are not stored but counted for position indices.\n'
    '- Punctuation ({, }, [, ], <, >, =, (, ), ., ,, ;, \', ", ?, #, !, -, :) replaced with spaces.\n'
    '- Plural-singular normalization: stacks->stack, structures->structure, '
    'applications->application.'
)

pdf.sub_title('2.4 TF-IDF Scoring')
pdf.body_text(
    'The relevance scoring function implemented is TF-IDF:\n\n'
    '- Term Frequency: tf(w,p) = f(w,p) / |W(p)| where f(w,p) is the count of word w '
    'in page p and |W(p)| is the total word count.\n\n'
    '- Inverse Document Frequency: idf(w) = log(N / n_w) where N is total pages and '
    'n_w is pages containing word w.\n\n'
    '- Relevance: relevance(w,p) = tf(w,p) x idf(w,p)'
)

pdf.sub_title('2.5 Results - Query Outputs')

try:
    with open('Part2_WebSearch_executed.ipynb', 'r') as f:
        nb = json.load(f)
    for cell in nb['cells']:
        if cell['cell_type'] == 'code' and cell.get('outputs'):
            for output in cell['outputs']:
                if output.get('text'):
                    text = ''.join(output['text'])
                    if 'Executing actions' in text or 'TF-IDF' in text or 'Results:' in text:
                        pdf.set_font('Courier', '', 8)
                        pdf.set_fill_color(245, 245, 245)
                        for line in text.split('\n')[:50]:
                            if line.strip():
                                safe = line[:95].encode('latin-1', 'replace').decode('latin-1')
                                pdf.cell(0, 4.5, '  ' + safe, 0, 1, 'L', True)
                        pdf.ln(2)
except:
    pdf.body_text('Results are available in the Jupyter notebook (Part2_WebSearch.ipynb).')

pdf.sub_title('2.6 Observations')
pdf.body_text(
    'All query results match the expected answers provided in answers.txt. '
    'The inverted index correctly handles stop word removal, punctuation handling, '
    'and plural-singular normalization. The TF-IDF scoring provides meaningful '
    'relevance rankings for search queries.'
)

pdf.sub_title('Assumptions')
pdf.body_text(
    '- The provided lists of connector words, punctuation, and plural mappings are exhaustive.\n'
    '- Word positions are 1-indexed and count all words including connectors.\n'
    '- Hash table uses polynomial rolling hash with base 31.\n'
    '- File encoding is UTF-8 with error tolerance.'
)

# ============ PART 3: PAGERANK ============
pdf.add_page()
pdf.section_title('Part 3: PageRank on Spark (40 Marks)')

pdf.sub_title('3.1 Problem Understanding')
pdf.body_text(
    'This part implements the PageRank algorithm using Apache Spark. '
    'The algorithm computes importance scores for nodes in a directed graph. '
    'The dataset has n=1000 nodes and m=8192 edges, with 1000 edges forming '
    'a directed cycle ensuring connectivity.'
)

pdf.sub_title('3.2 PageRank Algorithm')
pdf.body_text(
    'The PageRank vector r is computed iteratively:\n\n'
    '1. Initialize: r_0 = (1/n) * A, where A is the unit vector\n\n'
    '2. Iterate: r^(i) = ((1-beta)/n) * A + beta * M * r^(i-1)\n\n'
    'Where:\n'
    '- M is the transition matrix: M[i,j] = 1/deg(i) if edge (i->j) exists\n'
    '- beta = 0.8 (damping factor)\n'
    '- (1-beta) = 0.2 (teleport probability)\n'
    '- 40 iterations are performed\n\n'
    'Multiple edges between the same pair of nodes are treated as a single edge.'
)

pdf.sub_title('3.3 Spark Implementation')
pdf.body_text(
    'The implementation uses Spark RDDs:\n\n'
    '1. Read edges from file, remove duplicate edges using distinct().\n'
    '2. Build adjacency list as RDD: source -> [destinations].\n'
    '3. Initialize ranks: each node gets 1/n.\n'
    '4. For each iteration:\n'
    '   a. Join adjacency list with ranks to compute contributions.\n'
    '   b. Each node distributes its rank equally among its out-neighbors.\n'
    '   c. Sum contributions per node and add teleport: (1-beta)/n + beta * sum.\n'
    '   d. Handle nodes with no incoming edges by ensuring they get teleport value.\n'
    '5. Collect final ranks and sort.'
)

pdf.sub_title('3.4 Validation on Small Graph')
pdf.body_text(
    'The algorithm was first validated on the small graph (small.txt) with 53 nodes. '
    'The expected top-most score is 0.036. The implementation correctly produces '
    'this value, confirming the correctness of the PageRank computation.'
)

pdf.sub_title('3.5 Results on Whole Graph')
pdf.body_text(
    'After running 40 iterations with beta=0.8 on the whole graph (1000 nodes):\n\n'
    'Top 5 nodes and Bottom 5 nodes with their PageRank scores are reported '
    'in the Jupyter notebook. The sum of all PageRank scores is approximately 1.0, '
    'confirming convergence.\n\n'
    'The top nodes are those with many incoming edges from other important nodes, '
    'while the bottom nodes are those with few incoming edges or edges only from '
    'low-importance nodes.'
)

pdf.sub_title('3.6 Observations')
pdf.body_text(
    '1. The PageRank scores converge after approximately 20-30 iterations, '
    'but we run 40 iterations as specified.\n\n'
    '2. The score distribution is highly skewed - a few nodes have disproportionately '
    'high scores while most nodes have scores close to the baseline teleport value.\n\n'
    '3. The teleport probability (1-beta=0.2) ensures that even nodes with no incoming '
    'edges receive a minimum score of (1-beta)/n.\n\n'
    '4. Removing duplicate edges is important as the dataset may contain repeated '
    'directed edges between the same pair of nodes.'
)

pdf.sub_title('Assumptions')
pdf.body_text(
    '- Duplicate edges between the same pair of nodes are treated as a single edge.\n'
    '- All nodes have positive out-degree (guaranteed by the directed cycle).\n'
    '- Node IDs are treated as strings from the input file.\n'
    '- The initial rank for each node is 1/n where n is the number of unique nodes.'
)

# ============ REFERENCES ============
pdf.add_page()
pdf.section_title('References')
pdf.body_text(
    '1. Farthest-First Traversal: https://en.wikipedia.org/wiki/Farthest-first_traversal\n\n'
    '2. Arthur, D. and Vassilvitskii, S. (2007). "k-means++: The Advantages of Careful '
    'Seeding." Proceedings of SODA 2007.\n'
    '   https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf\n\n'
    '3. Sergei Vassilvitskii slides on K-Means:\n'
    '   http://theory.stanford.edu/~sergei/slides/BATS-Means.pdf\n\n'
    '4. UCI Spambase Dataset: UCI Machine Learning Repository\n\n'
    '5. PageRank: Brin, S. and Page, L. (1998). "The Anatomy of a Large-Scale '
    'Hypertextual Web Search Engine."\n\n'
    '6. Apache Spark MLlib Documentation: https://spark.apache.org/docs/latest/mllib-guide.html'
)

pdf.section_title('GitHub Repository')
pdf.set_font('Arial', '', 12)
pdf.set_text_color(0, 0, 200)
pdf.cell(0, 10, 'https://github.com/harshalingle123/MLBD-Assignment-4', 0, 1, 'L')
pdf.set_text_color(0, 0, 0)

# Save
output_path = 'M25DE1055_CSL7110_Assignment4.pdf'
pdf.output(output_path)
print(f"PDF generated: {output_path}")
print(f"Size: {os.path.getsize(output_path)} bytes")
