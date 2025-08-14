@extends('layouts.app')

@section('content')
    @if ($dataset->count() > 0)
        <div class="row">
            @foreach ($dataset as $image)
                <div class="col-md-4 mb-4">
                    <div class="card">
                        <img src="{{ asset($image->url) }}" class="card-img-top img-fluid" style="width: 500px; height: 250px; object-fit: scale-down;" alt="Image">
                        <div class="card-body">
                            <h5 class="card-title">Image ID: {{ $image->id }}</h5>
                            <p class="card-text">Created At: {{ $image->created_at->format('d M Y') }}</p>
                            <p class="card-text">Image Name : {{ $image->name }}</p>
                            <p class="card-text">Image Description : {{ $image->description }}</p>
                            <!-- Optional: Add more information about the dataset here -->
                            {{-- <a href="#" class="btn btn-primary">View Details</a> --}}
                        </div>
                    </div>
                </div>
            @endforeach
        </div>
    @else
        <p class="text-center">No images found.</p>
    @endif
@endsection

