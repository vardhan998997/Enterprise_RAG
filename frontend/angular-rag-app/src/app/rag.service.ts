import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class RagService {

  BASE_URL = "http://localhost:8000";

  constructor(private http: HttpClient) {}

  uploadPDF(file: any){
    const form = new FormData();
    form.append('file', file);
    return this.http.post(`${this.BASE_URL}/ingest/pdf`, form);
  }

  uploadCSV(file: any){
    const form = new FormData();
    form.append('file', file);
    return this.http.post(`${this.BASE_URL}/ingest/csv`, form);
  }

  uploadWebsite(url: string){
    const form = new FormData();
    form.append('url', url);
    return this.http.post(`${this.BASE_URL}/ingest/website`, form);
  }

  askQuestion(q: string){
    const form = new FormData();
    form.append('q', q);
    return this.http.post(`${this.BASE_URL}/query`, form);
  }
}
