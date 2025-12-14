from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for problems
problems = []
problem_id_counter = 1


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok", "message": "API is running"})


@app.route('/api/problems', methods=['GET'])
def get_problems():
    """Get all problems"""
    return jsonify({"problems": problems})


@app.route('/api/problems/<int:problem_id>', methods=['GET'])
def get_problem(problem_id):
    """Get a specific problem by ID"""
    problem = next((p for p in problems if p['id'] == problem_id), None)
    if problem:
        return jsonify(problem)
    return jsonify({"error": "Problem not found"}), 404


@app.route('/api/problems', methods=['POST'])
def create_problem():
    """Create a new problem"""
    global problem_id_counter

    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400

    problem = {
        "id": problem_id_counter,
        "title": data['title'],
        "description": data.get('description', ''),
        "status": data.get('status', 'pending'),
        "solution": data.get('solution', '')
    }

    problems.append(problem)
    problem_id_counter += 1

    return jsonify(problem), 201


@app.route('/api/problems/<int:problem_id>', methods=['PUT'])
def update_problem(problem_id):
    """Update an existing problem"""
    problem = next((p for p in problems if p['id'] == problem_id), None)
    if not problem:
        return jsonify({"error": "Problem not found"}), 404

    data = request.get_json()
    problem['title'] = data.get('title', problem['title'])
    problem['description'] = data.get('description', problem['description'])
    problem['status'] = data.get('status', problem['status'])
    problem['solution'] = data.get('solution', problem['solution'])

    return jsonify(problem)


@app.route('/api/problems/<int:problem_id>', methods=['DELETE'])
def delete_problem(problem_id):
    """Delete a problem"""
    global problems
    problem = next((p for p in problems if p['id'] == problem_id), None)
    if not problem:
        return jsonify({"error": "Problem not found"}), 404

    problems = [p for p in problems if p['id'] != problem_id]
    return jsonify({"message": "Problem deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
