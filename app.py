from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Demo songs (no YouTube extraction needed)
DEMO_SONGS = [
    {
        'id': '1',
        'title': 'Summer Vibes',
        'artist': 'The Groove',
        'thumbnail': 'https://via.placeholder.com/200?text=Summer+Vibes',
        'duration': 240,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3'
    },
    {
        'id': '2',
        'title': 'Midnight Dreams',
        'artist': 'Luna Echo',
        'thumbnail': 'https://via.placeholder.com/200?text=Midnight+Dreams',
        'duration': 285,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3'
    },
    {
        'id': '3',
        'title': 'Electric Heart',
        'artist': 'Synth Wave',
        'thumbnail': 'https://via.placeholder.com/200?text=Electric+Heart',
        'duration': 215,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3'
    },
    {
        'id': '4',
        'title': 'Ocean Breeze',
        'artist': 'Wave Riders',
        'thumbnail': 'https://via.placeholder.com/200?text=Ocean+Breeze',
        'duration': 198,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3'
    },
    {
        'id': '5',
        'title': 'Forest Walk',
        'artist': 'Nature Sounds',
        'thumbnail': 'https://via.placeholder.com/200?text=Forest+Walk',
        'duration': 255,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3'
    },
    {
        'id': '6',
        'title': 'Night City',
        'artist': 'Urban Beats',
        'thumbnail': 'https://via.placeholder.com/200?text=Night+City',
        'duration': 220,
        'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3'
    },
]

playlists = []
liked_songs = []

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/search')
def api_search():
    """Search demo songs"""
    query = request.args.get('q', '').lower().strip()
    
    if not query:
        return jsonify({'songs': DEMO_SONGS})
    
    # Filter songs by query
    results = [song for song in DEMO_SONGS if query in song['title'].lower() or query in song['artist'].lower()]
    
    if not results:
        results = DEMO_SONGS  # Return all if no match
    
    return jsonify({'songs': results})

@app.route('/api/song/<song_id>')
def api_get_song(song_id):
    """Get song details"""
    for song in DEMO_SONGS:
        if song['id'] == song_id:
            return jsonify({'song': song})
    
    return jsonify({'error': 'Song not found'}), 404

@app.route('/api/songs')
def api_get_all_songs():
    """Get all songs"""
    return jsonify({'songs': DEMO_SONGS})

@app.route('/api/playlists')
def api_get_playlists():
    """Get all playlists"""
    return jsonify({'playlists': playlists})

@app.route('/api/playlist/create', methods=['POST'])
def api_create_playlist():
    """Create playlist"""
    data = request.get_json()
    name = data.get('name', 'My Playlist')
    
    playlist = {
        'id': len(playlists),
        'name': name,
        'songs': []
    }
    
    playlists.append(playlist)
    return jsonify({'playlist': playlist})

@app.route('/api/liked')
def api_get_liked():
    """Get liked songs"""
    return jsonify({'songs': liked_songs})

@app.route('/api/liked/add', methods=['POST'])
def api_add_liked():
    """Add to liked"""
    data = request.get_json()
    song = data.get('song')
    
    if song and song not in liked_songs:
        liked_songs.append(song)
    
    return jsonify({'success': True})

@app.route('/api/status')
def api_status():
    return jsonify({
        'status': 'online',
        'app': 'Sanchit Music',
        'version': '2.0 (WORKING)',
        'made_by': 'SANCHIT KUMAR',
        'songs_available': len(DEMO_SONGS)
    })

if __name__ == '__main__':
    print('🎵 Sanchit Music - WORKING VERSION')
    print('👤 Made by SANCHIT KUMAR')
    print(f'📡 Total Songs: {len(DEMO_SONGS)}')
    print('📡 http://zeus.hidencloud.com:24579')
    print('✅ All features working!')
    app.run(host='0.0.0.0', port=24579, debug=False, threaded=True)
