from app import create_app

app = create_app()

if __name__ == '__main__':
    # Running on 0.0.0.0 to make it accessible if needed, on port 5000
    app.run(debug=True, host='0.0.0.0', port=5000)
